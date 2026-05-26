from __future__ import annotations

from dataclasses import dataclass

from amfs.schemas import SearchHit


@dataclass(slots=True)
class QueryMetrics:
    recall_at_k: float
    mrr: float
    evidence_hit: float
    latency_ms: float


def score_query(hits: list[SearchHit], relevant_ids: set[str], latency_ms: float, k: int) -> QueryMetrics:
    returned = [hit.record.id for hit in hits[:k]]
    relevant_returned = relevant_ids & set(returned)
    recall = len(relevant_returned) / max(1, len(relevant_ids))
    reciprocal_rank = 0.0
    for idx, record_id in enumerate(returned, start=1):
        if record_id in relevant_ids:
            reciprocal_rank = 1.0 / idx
            break
    evidence_hit = 1.0 if any(hit.path and hit.evidence for hit in hits[:k]) else 0.0
    return QueryMetrics(recall, reciprocal_rank, evidence_hit, latency_ms)


def aggregate(metrics: list[QueryMetrics]) -> dict[str, float]:
    n = max(1, len(metrics))
    return {
        "recall@k": sum(metric.recall_at_k for metric in metrics) / n,
        "mrr": sum(metric.mrr for metric in metrics) / n,
        "evidence_accuracy": sum(metric.evidence_hit for metric in metrics) / n,
        "latency_ms": sum(metric.latency_ms for metric in metrics) / n,
    }

