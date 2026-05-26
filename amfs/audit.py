from __future__ import annotations

import json
from pathlib import Path

from amfs.schemas import SearchHit, utc_now


class AuditLogger:
    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def log_search(self, query: str, hits: list[SearchHit], filters: dict[str, object] | None = None) -> None:
        event = {
            "time": utc_now(),
            "query": query,
            "filters": filters or {},
            "hits": [
                {
                    "id": hit.record.id,
                    "path": hit.path,
                    "version": hit.record.version,
                    "timestamp": hit.record.timestamp,
                    "score": hit.score,
                    "reason": hit.reason,
                    "evidence": hit.evidence,
                }
                for hit in hits
            ],
        }
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(event, ensure_ascii=False) + "\n")

