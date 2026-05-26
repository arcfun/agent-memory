from __future__ import annotations

import re
import time
from collections import defaultdict
from pathlib import Path

from amfs.audit import AuditLogger
from amfs.encoding import tokenize
from amfs.embeddings import HashEmbedding, cosine
from amfs.retriever import HybridRetriever
from amfs.schemas import MemoryRecord, SearchHit
from amfs.store import MemoryStore


class MemorySystem:
    name = "base"

    def add(self, record: MemoryRecord) -> None:
        raise NotImplementedError

    def search(self, query: str, filters: dict[str, object] | None = None, top_k: int = 5) -> list[SearchHit]:
        raise NotImplementedError

    def storage_bytes(self) -> int:
        return 0


class VectorRAG(MemorySystem):
    name = "vector_rag"

    def __init__(self) -> None:
        self.embedding = HashEmbedding()
        self.items: list[tuple[MemoryRecord, list[float]]] = []

    def add(self, record: MemoryRecord) -> None:
        self.items.append((record, self.embedding.embed(record.body)))

    def search(self, query: str, filters: dict[str, object] | None = None, top_k: int = 5) -> list[SearchHit]:
        query_vec = self.embedding.embed(query)
        hits = []
        for record, vector in self.items:
            if not _matches(record, filters):
                continue
            score = cosine(query_vec, vector)
            hits.append(SearchHit(record, score, "pure hash-vector similarity", record.body[:220]))
        return sorted(hits, key=lambda hit: hit.score, reverse=True)[:top_k]

    def storage_bytes(self) -> int:
        return sum(len(record.body.encode("utf-8")) for record, _ in self.items)


class HierarchicalMemory(MemorySystem):
    name = "hierarchical_memory"

    def __init__(self, working_limit: int = 40) -> None:
        self.working_limit = working_limit
        self.working: list[MemoryRecord] = []
        self.archive = VectorRAG()

    def add(self, record: MemoryRecord) -> None:
        self.working.append(record)
        if len(self.working) > self.working_limit:
            self.archive.add(self.working.pop(0))

    def search(self, query: str, filters: dict[str, object] | None = None, top_k: int = 5) -> list[SearchHit]:
        query_terms = set(tokenize(query))
        working_hits = []
        for record in self.working:
            if not _matches(record, filters):
                continue
            overlap = len(query_terms & set(tokenize(record.body)))
            working_hits.append(SearchHit(record, float(overlap), "working-memory lexical hit", record.body[:220]))
        archive_hits = self.archive.search(query, filters, top_k)
        return sorted(working_hits + archive_hits, key=lambda hit: hit.score, reverse=True)[:top_k]

    def storage_bytes(self) -> int:
        return self.archive.storage_bytes() + sum(len(record.body.encode("utf-8")) for record in self.working)


class GraphMemory(MemorySystem):
    name = "graph_memory"

    def __init__(self) -> None:
        self.records: list[MemoryRecord] = []
        self.entity_index: dict[str, set[str]] = defaultdict(set)

    def add(self, record: MemoryRecord) -> None:
        self.records.append(record)
        for entity in _entities(record.body + " " + " ".join(record.tags + record.key_events)):
            self.entity_index[entity].add(record.id)

    def search(self, query: str, filters: dict[str, object] | None = None, top_k: int = 5) -> list[SearchHit]:
        query_entities = _entities(query)
        candidate_ids = set()
        for entity in query_entities:
            candidate_ids |= self.entity_index.get(entity, set())
        if not candidate_ids:
            candidate_ids = {record.id for record in self.records}
        hits = []
        terms = set(tokenize(query))
        for record in self.records:
            if record.id not in candidate_ids or not _matches(record, filters):
                continue
            entity_score = len(query_entities & _entities(record.body))
            lexical_score = len(terms & set(tokenize(record.body)))
            score = float(entity_score * 2 + lexical_score)
            hits.append(SearchHit(record, score, "entity graph expansion + lexical rerank", record.body[:220]))
        return sorted(hits, key=lambda hit: hit.score, reverse=True)[:top_k]

    def storage_bytes(self) -> int:
        return sum(len(record.body.encode("utf-8")) for record in self.records)


class AMFSSystem(MemorySystem):
    name = "amfs"

    def __init__(self, root: str | Path) -> None:
        self.store = MemoryStore(root)
        self.retriever = HybridRetriever(self.store)
        self.audit = AuditLogger(Path(root) / "audit" / "search.jsonl")

    def add(self, record: MemoryRecord) -> None:
        self.store.add(record)

    def search(self, query: str, filters: dict[str, object] | None = None, top_k: int = 5) -> list[SearchHit]:
        hits = self.retriever.search(query, filters, top_k, mode="hybrid")
        self.audit.log_search(query, hits, filters)
        return hits

    def storage_bytes(self) -> int:
        root = self.store.root
        return sum(path.stat().st_size for path in root.rglob("*") if path.is_file())


def timed_search(system: MemorySystem, query: str, filters: dict[str, object] | None, top_k: int) -> tuple[list[SearchHit], float]:
    start = time.perf_counter()
    hits = system.search(query, filters, top_k)
    return hits, (time.perf_counter() - start) * 1000.0


def _matches(record: MemoryRecord, filters: dict[str, object] | None) -> bool:
    if not filters:
        return True
    for key, value in filters.items():
        if key in {"start", "end"}:
            continue
        if value is not None and getattr(record, key) != value:
            return False
    if filters.get("start") and record.timestamp < str(filters["start"]):
        return False
    if filters.get("end") and record.timestamp > str(filters["end"]):
        return False
    return True


def _entities(text: str) -> set[str]:
    candidates = set(re.findall(r"\b[A-Z][A-Za-z0-9_-]{2,}\b", text))
    candidates |= {token for token in tokenize(text) if token.startswith(("proj", "user", "repo", "doc"))}
    return candidates

