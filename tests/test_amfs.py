from __future__ import annotations

import json
import unittest
from pathlib import Path
from uuid import uuid4

from amfs.audit import AuditLogger
from amfs.compaction import compact_dialogue
from amfs.retriever import HybridRetriever
from amfs.schemas import MemoryRecord
from amfs.store import MemoryStore


class AMFSTest(unittest.TestCase):
    def test_add_update_search_and_audit(self) -> None:
        tmp = Path.cwd() / "runs" / "unit_tests" / uuid4().hex
        tmp.mkdir(parents=True, exist_ok=True)
        store = MemoryStore(tmp)
        record = MemoryRecord(
            patient_id="user_001",
            session_id="s1",
            type="fact",
            body="Alice prefers concise summaries for ProjectX.",
            tags=["ProjectX"],
            key_events=["concise summaries"],
        )
        store.add(record)
        updated = store.update(record.id, "Alice now prefers detailed changelogs for ProjectX.")

        self.assertEqual(updated.version, 2)
        self.assertEqual(store.read(record.id).superseded_by, updated.id)  # type: ignore[union-attr]

        hits = HybridRetriever(store).search("What does Alice prefer for ProjectX?", {"patient_id": "user_001"})
        self.assertTrue(hits)
        self.assertEqual(hits[0].record.patient_id, "user_001")
        self.assertTrue(Path(hits[0].path or "").exists())

        audit = AuditLogger(Path(tmp) / "audit.jsonl")
        audit.log_search("ProjectX preference", hits)
        line = (Path(tmp) / "audit.jsonl").read_text(encoding="utf-8").strip()
        self.assertEqual(json.loads(line)["hits"][0]["version"], hits[0].record.version)
        store.close()

    def test_compaction_preserves_sources(self) -> None:
        record = compact_dialogue(
            "user_002",
            "s1",
            [
                {"speaker": "user", "text": "Remember ProjectY uses SQLite.", "event": "SQLite"},
                {"speaker": "agent", "text": "Noted."},
            ],
        )
        self.assertIn("Source Turns", record.body)
        self.assertEqual(record.source_span, "s1:1-2")
        self.assertIn("SQLite", record.key_events)


if __name__ == "__main__":
    unittest.main()
