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

## Detailed scenario walkthroughs

Use these as interview response models. Explain diagnosis, trade-offs, validation,
and the follow-up risk; do not invent benchmark or production results.

### Scenario: Spark job suddenly becomes slow
**Problem:** A scheduled job that previously completed within its SLA now takes substantially longer.

**Connected topics:** Spark UI, Catalyst, AQE, shuffle, partitioning, skew, file layout, source and sink I/O.

**Possible root causes:** Volume growth, new skewed keys, small-file explosion, cache eviction, join-cardinality change, storage throttling, or increased shuffle partitions.

**Investigation:** Establish runtime and row-volume baseline. Inspect jobs/stages/tasks, slowest task, shuffle read/write, spill, GC, input size, and executor utilization. Check query plans for accidental broadcasts or expensive joins.

**Solution:** Filter and project earlier, reduce unnecessary shuffles, replace unsafe UDFs, tune broadcast only for small proven dimensions, adjust partition count, compact data, and address skew in the join key.

**Code:** Use `explain(mode="formatted")`, `broadcast(...)` only after size/cardinality evidence, and `repartition(...)` based on measured input and shuffle.

**Validation:** Compare rows, sums/distinct keys, and key-level reconciliation; verify runtime and cost under representative volume.

**Senior-level follow-ups:** Which symptoms indicate CPU, memory, network, or I/O bottlenecks? Why can an apparently larger cluster not improve a skewed stage?

### Scenario: MERGE fails or produces incorrect rows
**Problem:** A Delta MERGE fails with duplicate match rows or updates the wrong customer/provider record.

**Connected topics:** MERGE, business keys, surrogate keys, deduplication, sequence columns, transaction conflicts.

**Possible root causes:** Duplicate source keys, stale source, wrong join predicate, many-to-many staging, and concurrent writes.

**Investigation:** Count source keys by business key and batch, inspect sequence/effective-date ordering, explain the MERGE predicate, and review transaction history.

**Solution:** Deduplicate and select one row per business key or construct an explicit staged update. Make the join predicate unique and add retry logic only when the write is idempotent.

**Validation:** Source/target key counts, matched/not-matched counts, one-current-row checks, and full reconciliation.

**Senior-level follow-ups:** When is SCD Type 1 more appropriate than Type 2? How do you handle multiple changes for the same key in one batch?

### Scenario: Incorrect watermark
**Problem:** A rerun skips or reprocesses records because the control-table watermark is updated at the wrong point.

**Connected topics:** Incremental loads, control tables, atomic writes, idempotency, source retention.

**Possible root causes:** Updating the watermark before successful target commit, non-monotonic timestamps, late records, and missing tie-breakers.

**Investigation:** Reconstruct source, Bronze, target, and control-table timestamps. Identify gaps and overlapping ranges.

**Solution:** Commit target and audit/control metadata in a sequenced transaction or recovery pattern. Advance by a bounded value and retain overlap where source delivery is late or non-monotonic.

**Code:** Filter `updated_at > last_watermark` and persist a safe watermark only after a successful write.

**Validation:** Count source rows against accepted, rejected, target, and audit rows for the same batch.

**Senior-level follow-ups:** Is exact-once possible for a database/API source, or is idempotency plus reconciliation the stronger guarantee?

### Scenario: Auto Loader duplicates or misses files
**Problem:** Files appear twice or are not discovered after a restart.

**Connected topics:** Auto Loader, checkpointing, file notifications/listing, schema location, duplicate delivery, atomic file arrival.

**Possible root causes:** Files renamed or overwritten, checkpoint lost, schema location mismatch, incomplete upload, or non-atomic delivery.

**Investigation:** Check source delivery timestamps, checkpoint state, cloud file events, rescued data, and target duplicates.

**Solution:** Deliver files atomically, use stable file identities and business keys, preserve/secure checkpoint and schema locations, and deduplicate in silver.

**Validation:** Compare unique file/checkpoint IDs, source counts, target count, and rerun behavior.

**Senior-level follow-ups:** What is the difference between exactly once file discovery and exactly once business-record delivery?

### Scenario: Kafka lag increases
**Problem:** The streaming pipeline cannot keep pace with incoming events.

**Connected topics:** Kafka/Event Hubs partitions, throughput, micro-batches, state, checkpoint, compute, sink capacity.

**Possible root causes:** Uneven partitions, skewed keys, expensive transformations, state growth, small micro-batches, Delta sink contention, or undersized compute.

**Investigation:** Compare input and processing rates, input lag, batch duration, partition distribution, shuffle, state size, and sink write duration.

**Solution:** Improve partition keys and producer distribution, optimize transformations and state cleanup, batch appropriately, reduce wide/shuffle operations, and scale the query based on measured bottlenecks.

**Validation:** Lag trend, processing rate versus input rate, state size, error count, and end-to-end record reconciliation.

**Senior-level follow-ups:** How does event-time watermarking differ from processing time? Which guarantees do checkpoints provide?

### Scenario: Unity Catalog access failure
**Problem:** The notebook can see the workspace but cannot read or write a table or storage location.

**Connected topics:** Workspace catalog binding, privileges, ownership, storage credentials, external locations, RBAC/ACL, identity.

**Possible root causes:** Missing `USE CATALOG`/`USE SCHEMA`/`SELECT`/`MODIFY`, wrong job identity, missing external location binding, or cloud IAM failure.

**Investigation:** Record the interactive and job identities, catalog hierarchy, effective grants, storage credential/external location, and exact failing operation.

**Solution:** Apply least-privilege grants to the required identities/groups and repair the storage credential/external location or cloud IAM separately.

**Validation:** Test read/write as the job identity in a non-production target and verify audit/log evidence.

**Senior-level follow-ups:** When would managed storage be preferable to external storage? How does service principal ownership differ from user ownership?

### Scenario: SCD Type 2 receives multiple changes
**Problem:** One source batch contains several updates for a provider/customer key.

**Connected topics:** Event ordering, deduplication, effective dates, merge staging, late data.

**Possible root causes:** Missing source sequence, same effective timestamp, duplicate changes, or a MERGE that cannot infer intermediate history.

**Investigation:** Compare source sequence and effective timestamps; identify duplicate business keys and conflicting values.

**Solution:** Deduplicate deterministically, sort changes, build intermediate or final versions, close current rows, and insert ordered history.

**Validation:** One current row per key, no effective-date overlap, correct source sequence, and key-level reconciliation.

**Senior-level follow-ups:** How should retroactive corrections differ from forward-effective changes?

### Scenario: Production deployment breaks a schema
**Problem:** A deployment succeeds but a downstream transform fails or interprets a column differently.

**Connected topics:** CI/CD, contracts, schema evolution, integration tests, rollout/rollback.

**Possible root causes:** Column rename/type change, missing downstream field, incompatible merge predicate, or environment-specific configuration.

**Investigation:** Review release diff, Delta history, data-quality contracts, and failing downstream plans/logs.

**Solution:** Add backward-compatible schema contracts, test sample edge cases, rollout bronze/silver/downstream dependencies, and restore or backfill only when safe.

**Validation:** Schema, row counts, key reconciliation, data-quality thresholds, and downstream smoke test.

**Senior-level follow-ups:** What can be deployed independently, and what needs an atomic multi-layer rollout?

### Scenario: Monthly compute cost increases
**Problem:** Platform cost rises without a corresponding increase in business value or volume.

**Connected topics:** Cost/DBU usage, cluster sizing, idle time, failed jobs, full scans, caching, small files.

**Possible root causes:** Oversized always-on clusters, duplicate scheduled runs, unnecessary full rescans, small files, broad cache use, or an inefficient serving query.

**Investigation:** Baseline runtime and cost by job/user, scan size, shuffle, idle time, reruns, cluster mode, and source/target volume.

**Solution:** Right-size or isolate workloads, tune scheduling/concurrency, use autoscaling/auto-termination where appropriate, remove unnecessary full scans, compact files, and optimize serving queries.

**Validation:** Cost/runtime/row-volume baseline, output correctness, and no SLA regression.

**Senior-level follow-ups:** Do you optimize cost, latency, resilience, or all three? How do you avoid cost measures creating correctness risk?

---
