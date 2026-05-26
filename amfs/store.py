from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any, Iterable

from amfs.encoding import dump_front_matter, load_front_matter
from amfs.embeddings import HashEmbedding
from amfs.schemas import MemoryRecord, SearchHit, utc_now


class MemoryStore:
    """Append-only readable memory files with SQLite metadata and vectors."""

    def __init__(self, root: str | Path, embedding: HashEmbedding | None = None) -> None:
        self.root = Path(root)
        self.memory_dir = self.root / "memories"
        self.db_path = self.root / "amfs.sqlite3"
        self.embedding = embedding or HashEmbedding()
        self.memory_dir.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        self._init_db()

    def close(self) -> None:
        self.conn.close()

    def _init_db(self) -> None:
        self.conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS memories (
                id TEXT PRIMARY KEY,
                patient_id TEXT NOT NULL,
                session_id TEXT NOT NULL,
                type TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                version INTEGER NOT NULL,
                superseded_by TEXT,
                stage TEXT,
                tags TEXT NOT NULL,
                key_events TEXT NOT NULL,
                emotion_state TEXT,
                source_span TEXT,
                path TEXT NOT NULL,
                body TEXT NOT NULL,
                embedding TEXT NOT NULL
            );
            CREATE INDEX IF NOT EXISTS idx_mem_patient_time ON memories(patient_id, timestamp);
            CREATE INDEX IF NOT EXISTS idx_mem_type ON memories(type);
            CREATE VIRTUAL TABLE IF NOT EXISTS memories_fts
            USING fts5(id UNINDEXED, body, tags, key_events);
            """
        )
        self.conn.commit()

    def add(self, record: MemoryRecord) -> MemoryRecord:
        path = self._record_path(record)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(dump_front_matter(record.metadata(), record.body), encoding="utf-8")
        embedding = self.embedding.embed(self._embedding_text(record))
        self.conn.execute(
            """
            INSERT INTO memories VALUES (
                :id, :patient_id, :session_id, :type, :timestamp, :version,
                :superseded_by, :stage, :tags, :key_events, :emotion_state,
                :source_span, :path, :body, :embedding
            )
            """,
            {
                "id": record.id,
                "patient_id": record.patient_id,
                "session_id": record.session_id,
                "type": record.type,
                "timestamp": record.timestamp,
                "version": record.version,
                "superseded_by": record.superseded_by,
                "stage": record.stage,
                "tags": json.dumps(record.tags, ensure_ascii=False),
                "key_events": json.dumps(record.key_events, ensure_ascii=False),
                "emotion_state": record.emotion_state,
                "source_span": record.source_span,
                "path": str(path),
                "body": record.body,
                "embedding": json.dumps(embedding),
            },
        )
        self.conn.execute(
            "INSERT INTO memories_fts(id, body, tags, key_events) VALUES (?, ?, ?, ?)",
            (record.id, record.body, " ".join(record.tags), " ".join(record.key_events)),
        )
        self.conn.commit()
        return record

    def update(self, old_id: str, body: str, **metadata: Any) -> MemoryRecord:
        old = self.read(old_id)
        if old is None:
            raise KeyError(old_id)
        new = MemoryRecord(
            patient_id=metadata.pop("patient_id", old.patient_id),
            session_id=metadata.pop("session_id", old.session_id),
            type=metadata.pop("type", old.type),
            body=body,
            timestamp=metadata.pop("timestamp", utc_now()),
            version=old.version + 1,
            stage=metadata.pop("stage", old.stage),
            tags=metadata.pop("tags", old.tags),
            key_events=metadata.pop("key_events", old.key_events),
            emotion_state=metadata.pop("emotion_state", old.emotion_state),
            source_span=metadata.pop("source_span", old.source_span),
            extra=metadata,
        )
        self.add(new)
        self.conn.execute("UPDATE memories SET superseded_by = ? WHERE id = ?", (new.id, old.id))
        self.conn.commit()
        self._sync_file_superseded(old_id, new.id)
        return new

    def read(self, record_id: str) -> MemoryRecord | None:
        row = self.conn.execute("SELECT * FROM memories WHERE id = ?", (record_id,)).fetchone()
        return self._row_to_record(row) if row else None

    def path_for(self, record_id: str) -> str | None:
        row = self.conn.execute("SELECT path FROM memories WHERE id = ?", (record_id,)).fetchone()
        return str(row["path"]) if row else None

    def iter_records(self, filters: dict[str, Any] | None = None) -> list[MemoryRecord]:
        rows = self._filtered_rows(filters)
        return [self._row_to_record(row) for row in rows]

    def timeline(self, patient_id: str, start: str | None = None, end: str | None = None) -> list[MemoryRecord]:
        filters: dict[str, Any] = {"patient_id": patient_id}
        if start:
            filters["start"] = start
        if end:
            filters["end"] = end
        return self.iter_records(filters)

    def _filtered_rows(self, filters: dict[str, Any] | None = None) -> list[sqlite3.Row]:
        filters = filters or {}
        clauses: list[str] = []
        params: list[Any] = []
        for key in ("patient_id", "session_id", "type", "stage"):
            if key in filters and filters[key] is not None:
                clauses.append(f"{key} = ?")
                params.append(filters[key])
        if filters.get("start"):
            clauses.append("timestamp >= ?")
            params.append(filters["start"])
        if filters.get("end"):
            clauses.append("timestamp <= ?")
            params.append(filters["end"])
        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        return list(self.conn.execute(f"SELECT * FROM memories {where} ORDER BY timestamp", params))

    def _record_path(self, record: MemoryRecord) -> Path:
        day = record.timestamp[:10]
        filename = f"{record.timestamp.replace(':', '').replace('+', 'Z')}_{record.id}_v{record.version}.md"
        return self.memory_dir / record.patient_id / day / filename

    def _sync_file_superseded(self, record_id: str, superseded_by: str) -> None:
        path = self.path_for(record_id)
        if not path:
            return
        file_path = Path(path)
        metadata, body = load_front_matter(file_path.read_text(encoding="utf-8"))
        metadata["superseded_by"] = superseded_by
        file_path.write_text(dump_front_matter(metadata, body), encoding="utf-8")

    def _row_to_record(self, row: sqlite3.Row) -> MemoryRecord:
        raw = dict(row)
        return MemoryRecord(
            id=raw["id"],
            patient_id=raw["patient_id"],
            session_id=raw["session_id"],
            type=raw["type"],
            timestamp=raw["timestamp"],
            version=raw["version"],
            superseded_by=raw["superseded_by"],
            stage=raw["stage"],
            tags=json.loads(raw["tags"]),
            key_events=json.loads(raw["key_events"]),
            emotion_state=raw["emotion_state"],
            source_span=raw["source_span"],
            body=raw["body"],
            extra={},
        )

    def _embedding_text(self, record: MemoryRecord) -> str:
        return " ".join([record.body, " ".join(record.tags), " ".join(record.key_events), record.type])

    def __enter__(self) -> "MemoryStore":
        return self

    def __exit__(self, *_: object) -> None:
        self.close()
