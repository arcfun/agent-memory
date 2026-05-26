from __future__ import annotations

from amfs.schemas import MemoryRecord, utc_now


def compact_dialogue(
    patient_id: str,
    session_id: str,
    turns: list[dict[str, str]],
    memory_type: str = "episode",
    stage: str | None = None,
) -> MemoryRecord:
    """Compress short-term dialogue into a readable long-memory record."""

    lines = [f"# Session {session_id}", "", "## Source Turns"]
    key_events: list[str] = []
    for idx, turn in enumerate(turns, start=1):
        speaker = turn.get("speaker", "unknown")
        text = turn.get("text", "")
        lines.append(f"- [{idx}] {speaker}: {text}")
        if turn.get("event"):
            key_events.append(turn["event"])
    summary = " ".join(turn.get("text", "") for turn in turns[:3])
    lines.extend(["", "## Compact Summary", summary[:800]])
    return MemoryRecord(
        patient_id=patient_id,
        session_id=session_id,
        type=memory_type,
        body="\n".join(lines),
        timestamp=utc_now(),
        stage=stage,
        key_events=key_events,
        source_span=f"{session_id}:1-{len(turns)}",
    )

