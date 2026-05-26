# AgentMemFS-Bench Paper Outline

## Thesis

Long-term agent memory should be evaluated as a maintainable file-system layer,
not only as a vector retrieval component. AMFS tests whether readable memory
files, metadata indexes, version chains, hybrid retrieval, and audit traces make
long-term memory more robust and inspectable as memory grows.

## Contributions

1. A problem formulation for file-system-oriented agent memory operations:
   append, update-by-version, filter, retrieve, trace, compact, and audit.
2. AMFS, a CPU-first prototype with Markdown/JSON front matter, SQLite metadata,
   deterministic vector indexes, hybrid retrieval, and JSONL audit logs.
3. AgentMemFS-Bench, a synthetic benchmark covering fact recall, timeline
   tracing, version rollback, conflict recognition, evidence localization, and
   long-range dependency queries.
4. A baseline suite covering pure vector memory, hierarchical memory, graph-like
   memory, and AMFS.

## Related Work Boundary

Use the PDF's long-memory and file-system-related thread only: Generative
Agents, Reflexion, TradingGPT, MemoryBank, MemGPT/Letta, HippoRAG, Optimus-1,
Memora, MedMemoryBench, and Storage-Reflection-Experience. Do not expand the
main paper around psychology-specific counseling systems, TRE reinforcement
learning, or cross-patient strategy abstraction.

## Experimental Questions

- Does metadata-filtered hybrid retrieval improve recall and latency as memory
  grows?
- Does append-only versioning improve version rollback and evidence localization?
- How much storage/index overhead does auditability introduce?
- How robust are systems under noise memories and stale memories?

