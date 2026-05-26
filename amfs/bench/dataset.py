from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from random import Random

from amfs.schemas import MemoryRecord


@dataclass(slots=True)
class BenchQuery:
    id: str
    query: str
    relevant_ids: set[str]
    filters: dict[str, object]
    task_type: str


@dataclass(slots=True)
class BenchDataset:
    records: list[MemoryRecord]
    queries: list[BenchQuery]


def build_dataset(scale: str = "small", seed: int = 7, noise_ratio: float = 0.2) -> BenchDataset:
    sizes = {"small": (8, 5), "medium": (30, 8), "large": (80, 10)}
    users, sessions = sizes.get(scale, sizes["small"])
    rng = Random(seed)
    base_time = datetime(2026, 1, 1, tzinfo=timezone.utc)
    records: list[MemoryRecord] = []
    queries: list[BenchQuery] = []

    for user_idx in range(users):
        user = f"user_{user_idx:03d}"
        project = f"Project{user_idx % 9}"
        repo = f"Repo{user_idx % 5}"
        preference = rng.choice(["concise summaries", "detailed changelogs", "table outputs", "risk-first reviews"])
        fact = _record(
            user,
            "profile",
            "fact",
            base_time,
            f"{user} prefers {preference} when working on {project}. Primary repository is {repo}.",
            tags=["profile", project, repo],
            events=[preference],
        )
        records.append(fact)
        queries.append(
            BenchQuery(
                f"q_fact_{user}",
                f"What output style does {user} prefer for {project}?",
                {fact.id},
                {"patient_id": user},
                "fact_recall",
            )
        )

        previous_decision_id = None
        for session_idx in range(sessions):
            day = base_time + timedelta(days=user_idx * 20 + session_idx)
            session = f"s{session_idx:02d}"
            decision = rng.choice(["use SQLite metadata", "keep append-only logs", "add graph expansion", "cache recent sessions"])
            event = _record(
                user,
                session,
                "episode",
                day,
                f"In {project}, {user} decided to {decision} for {repo}. This updates the memory design notes.",
                tags=["episode", project, repo],
                events=[decision],
            )
            records.append(event)
            previous_decision_id = event.id
            if session_idx == sessions - 1:
                queries.append(
                    BenchQuery(
                        f"q_latest_{user}",
                        f"What was the latest design decision for {project} in {repo}?",
                        {event.id},
                        {"patient_id": user},
                        "timeline_tracing",
                    )
                )

            if session_idx == sessions // 2:
                old_body = f"{user} set {repo} branch policy to squash merges for {project}."
                updated_body = f"{user} changed {repo} branch policy from squash merges to merge commits for {project}."
                old = _record(user, session, "decision", day, old_body, tags=["version", project, repo], events=["squash merges"])
                new = MemoryRecord(
                    patient_id=user,
                    session_id=session,
                    type="decision",
                    body=updated_body,
                    timestamp=(day + timedelta(hours=1)).isoformat(),
                    version=2,
                    tags=["version", project, repo],
                    key_events=["merge commits"],
                )
                old.superseded_by = new.id
                records.extend([old, new])
                queries.append(
                    BenchQuery(
                        f"q_version_{user}",
                        f"What branch policy replaced squash merges for {repo}?",
                        {new.id},
                        {"patient_id": user, "type": "decision"},
                        "version_rollback",
                    )
                )

        assert previous_decision_id is not None
        queries.append(
            BenchQuery(
                f"q_evidence_{user}",
                f"Find evidence about {user}'s work on {repo} and {project}.",
                {fact.id, previous_decision_id},
                {"patient_id": user},
                "evidence_localization",
            )
        )

    noise_count = int(len(records) * noise_ratio)
    for idx in range(noise_count):
        user = f"noise_{idx:03d}"
        records.append(
            _record(
                user,
                "noise",
                "episode",
                base_time + timedelta(days=idx),
                f"Noise note {idx}: unrelated grocery, calendar, and generic chatter without benchmark answers.",
                tags=["noise"],
                events=["noise"],
            )
        )
    return BenchDataset(records=records, queries=queries)


def _record(
    user: str,
    session: str,
    memory_type: str,
    time: datetime,
    body: str,
    tags: list[str],
    events: list[str],
) -> MemoryRecord:
    return MemoryRecord(
        patient_id=user,
        session_id=session,
        type=memory_type,
        body=body,
        timestamp=time.isoformat(),
        tags=tags,
        key_events=events,
        stage="general",
    )

