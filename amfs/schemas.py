from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
from uuid import uuid4


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


@dataclass(slots=True)
class MemoryRecord:
    """Canonical record stored as readable markdown plus indexed metadata."""

    patient_id: str
    session_id: str
    type: str
    body: str
    timestamp: str = field(default_factory=utc_now)
    id: str = field(default_factory=lambda: uuid4().hex)
    version: int = 1
    superseded_by: str | None = None
    stage: str | None = None
    tags: list[str] = field(default_factory=list)
    key_events: list[str] = field(default_factory=list)
    emotion_state: str | None = None
    source_span: str | None = None
    extra: dict[str, Any] = field(default_factory=dict)

    def metadata(self) -> dict[str, Any]:
        data: dict[str, Any] = {
            "id": self.id,
            "patient_id": self.patient_id,
            "session_id": self.session_id,
            "type": self.type,
            "timestamp": self.timestamp,
            "version": self.version,
            "superseded_by": self.superseded_by,
            "stage": self.stage,
            "tags": self.tags,
            "key_events": self.key_events,
            "emotion_state": self.emotion_state,
            "source_span": self.source_span,
        }
        data.update(self.extra)
        return data


@dataclass(slots=True)
class SearchHit:
    record: MemoryRecord
    score: float
    reason: str
    evidence: str
    path: str | None = None

