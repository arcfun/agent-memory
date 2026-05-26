# Agent Memory File System (AMFS)

This repository is a CPU-first prototype for a CCF-A style systems/benchmark paper:
**AgentMemFS-Bench: File-System-Oriented Long-Term Memory for Agents**.

The scope is intentionally narrow:

- Study long-term agent memory as a maintainable file-system problem.
- Provide an auditable AMFS prototype with readable memory files, SQLite metadata,
  version chains, hybrid retrieval, and audit logs.
- Provide a synthetic benchmark for general agent long-memory tasks.
- Compare AMFS with lightweight baselines inspired by VectorRAG, hierarchical
  memory, and graph memory.

It does **not** implement psychology-domain agents, TRE reinforcement learning,
PPO/GRPO training, or cross-patient strategy abstraction.

## Quick Start

```powershell
python -m amfs.bench.run_benchmark --scale small --workdir runs/small
python -m unittest discover tests
```

Use the bundled Codex Python if needed:

```powershell
& 'C:\Users\zhang\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' -m amfs.bench.run_benchmark --scale small --workdir runs/small
```

## Main Components

- `amfs.store.MemoryStore`: append-only Markdown + YAML-front-matter memory files,
  SQLite metadata, version lookup, and timeline queries.
- `amfs.retriever.HybridRetriever`: metadata filtering, keyword scoring, hash-vector
  semantic scoring, and hybrid reranking.
- `amfs.audit.AuditLogger`: JSONL retrieval trace with file path, version, timestamp,
  score, and evidence snippet.
- `amfs.compaction.compact_dialogue`: session-to-long-memory compaction that keeps
  source references.
- `amfs.baselines`: CPU-only `VectorRAG`, `HierarchicalMemory`, `GraphMemory`, and
  `AMFSSystem` adapters.
- `amfs.bench`: dataset generation, metrics, and benchmark runner.

## Paper Mapping

The prototype supports the planned paper sections:

- Problem formulation: file-system operations for long-term agent memory.
- System design: readable memory files, metadata index, version chains, hybrid retrieval.
- Benchmark: fact recall, timeline tracing, version rollback, conflict detection,
  evidence localization, and long-range dependency queries.
- Experiments: recall@k, MRR, evidence accuracy, latency, storage overhead, auditability,
  and robustness under memory growth/noise.

