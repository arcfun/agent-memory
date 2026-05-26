from __future__ import annotations

import json
import math
from collections import Counter

from amfs.encoding import snippet, tokenize
from amfs.embeddings import HashEmbedding, cosine
from amfs.schemas import SearchHit
from amfs.store import MemoryStore


class HybridRetriever:
    """Metadata filtering plus lexical and hash-vector semantic scoring."""

    def __init__(self, store: MemoryStore, embedding: HashEmbedding | None = None) -> None:
        self.store = store
        self.embedding = embedding or store.embedding

    def search(
        self,
        query: str,
        filters: dict[str, object] | None = None,
        top_k: int = 5,
        mode: str = "hybrid",
    ) -> list[SearchHit]:
        query_vec = self.embedding.embed(query)
        query_terms = Counter(tokenize(query))
        rows = self.store._filtered_rows(filters)
        hits: list[SearchHit] = []
        for row in rows:
            record = self.store._row_to_record(row)
            text = " ".join([record.body, " ".join(record.tags), " ".join(record.key_events)])
            lexical = self._lexical_score(query_terms, text)
            semantic = cosine(query_vec, json.loads(row["embedding"]))
            if mode == "keyword":
                score = lexical
            elif mode == "vector":
                score = semantic
            else:
                score = 0.45 * lexical + 0.55 * semantic
            if score <= 0 and query_terms:
                continue
            reason = f"mode={mode}; lexical={lexical:.3f}; semantic={semantic:.3f}"
            hits.append(SearchHit(record, score, reason, snippet(record.body, query), self.store.path_for(record.id)))
        hits.sort(key=lambda hit: hit.score, reverse=True)
        return hits[:top_k]

    def _lexical_score(self, query_terms: Counter[str], text: str) -> float:
        text_terms = Counter(tokenize(text))
        if not query_terms or not text_terms:
            return 0.0
        overlap = sum(min(count, text_terms[term]) for term, count in query_terms.items())
        return overlap / math.sqrt(sum(query_terms.values()) * sum(text_terms.values()))

