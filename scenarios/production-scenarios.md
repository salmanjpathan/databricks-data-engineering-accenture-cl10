# Production Scenario Bank

[Back to roadmap](../README.md)

## 24. Scenario bank: production problems and connected topics

Use these to practice explaining the problem, diagnosing root cause, implementing the fix, and validating the result.

### A. Architecture and ingestion
1. Design a Bronze/Silver/Gold pipeline for multiple source systems. — Medallion, Delta, ingestion, data modeling.
2. Ingest 100 source tables using one reusable framework. — Metadata tables, ADF, dynamic parameters, concurrency.
3. Source has no reliable update timestamp. — CDC, snapshots, hashes, reconciliation.
4. REST API uses pagination and rate limits. — API ingestion, retry, checkpoint, idempotency.
5. Source file is delivered twice. — Auto Loader, checkpointing, deduplication, file identity.
6. File schema changes unexpectedly. — Explicit schema, schema evolution, rescued data, contracts.
7. File arrives before upload is complete. — Atomic delivery, readiness checks, ingestion design.
8. Source is unavailable during scheduled load. — Retry, durable landing, SLA, recovery.

### B. Spark and PySpark
9. Spark job becomes slow after data volume grows. — Spark UI, shuffle, skew, partitions, AQE.
10. One task runs much longer than others. — Skew, partition distribution, salting, skew join.
11. Driver crashes during collect. — Driver memory, distributed processing, avoid collect.
12. Executor OOM occurs during join. — Join strategy, broadcast, partition size, memory.
13. Job has excessive shuffle. — Wide transformations, join plan, aggregation, partitioning.
14. Job creates too many tiny tasks. — Input partitions, coalesce, file sizing.
15. Python UDF slows down transformation. — Native functions, serialization overhead, Pandas UDF trade-offs.
16. Join results have more rows than expected. — Join cardinality, duplicate keys, profiling.
17. Nulls change aggregation results. — SQL null semantics, fill/validation, business rules.
18. Need latest record per business key. — Window functions, ordering, deduplication.

### C. Delta Lake and incremental processing
19. MERGE fails because source has duplicate keys. — Deduplicate and sequence source before merge.
20. Incremental pipeline creates duplicate records after retry. — Idempotency, stable keys, merge, audit.
21. Watermark is advanced before write completes. — Atomicity, control table sequencing, retry design.
22. Two writers modify the same Delta table. — Concurrency, optimistic transactions, retry strategy.
23. Accidental delete must be reversed. — History, time travel, RESTORE, retention limits.
24. VACUUM removes files needed for older versions. — Retention, time travel, safe maintenance.
25. MERGE becomes slow as table grows. — File layout, pruning, clustering, rewrite analysis.
26. Need to identify inserts, updates, and deletes since last run. — CDC, CDF, source sequence.
27. Source updates arrive out of order. — Event sequence, deduplication, late event correction.
28. Schema change breaks downstream pipeline. — Schema contract, compatibility, evolution strategy.

### D. SCD and data modeling
29. Customer address changes but history must be preserved. — SCD Type 2, effective dates, current flag.
30. Multiple changes for one key arrive in one batch. — Ordering, staging, deduplication, multiple versions.
31. Fact arrives before dimension. — Unknown member, inferred dimension, late-arriving dimension.
32. Dimension record is deleted at source. — Soft delete, end dating, downstream rules.
33. Need to correct historical attributes. — Retroactive SCD, reprocessing, auditability.
34. Fact-to-dimension counts do not reconcile. — Grain, keys, referential integrity, validation.

### E. Streaming
35. Kafka input rate exceeds Spark processing rate. — Lag, partitions, throughput, compute, micro-batch tuning.
36. Streaming query restarts after failure. — Checkpoint, offsets, state recovery.
37. Late events arrive beyond expected delay. — Watermarks, allowed lateness, business policy.
38. State store grows continuously. — Stateful operations, watermark, state cleanup.
39. Duplicate events are written to Delta. — Checkpoint, event ID, idempotent sink.
40. Kafka partitions are unevenly loaded. — Partition key, skew, producer distribution.
41. Need to replay historical events. — Offsets, retention, replay, deduplication.
42. Streaming schema changes. — Parsing, schema compatibility, checkpoint-safe rollout.

### F. Governance, orchestration, and production
43. Job can see workspace but cannot read a table. — Identity, Unity Catalog grants, workspace binding.
44. Databricks can read but cannot write to ADLS. — Storage credential, external location, RBAC/ACL.
45. ADF succeeds but Databricks output is incomplete. — End-to-end checks, row counts, status contracts.
46. Job is launched twice concurrently. — Concurrency, idempotency, run control.
47. Pipeline fails after Bronze but before Silver. — Layer restart, checkpoints, deterministic transforms.
48. Production deployment breaks schema. — CI/CD, contracts, integration tests, rollback.
49. Business reports incorrect totals. — Reconciliation, aggregation grain, duplicate records.
50. Monthly compute cost increases. — Usage metrics, cluster sizing, idle compute, query optimization.
51. SLA is missed due to upstream dependency. — Dependency monitoring, freshness, alerting, escalation.
52. Need to prove no records were lost. — Control totals, audit table, offsets, reconciliation.

---
