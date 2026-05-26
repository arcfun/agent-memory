from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from amfs.baselines import AMFSSystem, GraphMemory, HierarchicalMemory, VectorRAG, timed_search
from amfs.bench.dataset import build_dataset
from amfs.bench.metrics import aggregate, score_query


def run(scale: str, workdir: str | Path, top_k: int = 5, noise_ratio: float = 0.2) -> dict[str, dict[str, float]]:
    workdir = Path(workdir)
    workdir.mkdir(parents=True, exist_ok=True)
    dataset = build_dataset(scale=scale, noise_ratio=noise_ratio)
    systems = [
        VectorRAG(),
        HierarchicalMemory(),
        GraphMemory(),
        AMFSSystem(workdir / "amfs"),
    ]
    results: dict[str, dict[str, float]] = {}
    rows: list[dict[str, object]] = []
    for system in systems:
        for record in dataset.records:
            system.add(record)
        query_metrics = []
        for query in dataset.queries:
            hits, latency = timed_search(system, query.query, query.filters, top_k)
            metrics = score_query(hits, query.relevant_ids, latency, top_k)
            query_metrics.append(metrics)
            rows.append(
                {
                    "system": system.name,
                    "query_id": query.id,
                    "task_type": query.task_type,
                    "recall": metrics.recall_at_k,
                    "mrr": metrics.mrr,
                    "evidence_accuracy": metrics.evidence_hit,
                    "latency_ms": metrics.latency_ms,
                    "top_hit": hits[0].record.id if hits else "",
                }
            )
        summary = aggregate(query_metrics)
        summary["storage_bytes"] = float(system.storage_bytes())
        summary["auditability"] = 1.0 if system.name == "amfs" else 0.0
        results[system.name] = summary

    (workdir / "summary.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    with (workdir / "queries.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description="Run AgentMemFS-Bench.")
    parser.add_argument("--scale", choices=["small", "medium", "large"], default="small")
    parser.add_argument("--workdir", default="runs/small")
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--noise-ratio", type=float, default=0.2)
    args = parser.parse_args()
    results = run(args.scale, args.workdir, args.top_k, args.noise_ratio)
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

