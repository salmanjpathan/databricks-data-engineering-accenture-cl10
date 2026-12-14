# End-to-End Architecture Patterns

[Back to roadmap](../README.md)

## 23. End-to-end architecture patterns [P0/P1]

### 23.1 Batch ingestion architecture

`Source DB / API / Files → ADF or ingestion process → ADLS Gen2 → Bronze Delta → Silver Delta → Gold Delta → BI / downstream consumers`

Know the purpose of every layer, the control tables, watermark handling, retry behavior, reconciliation, and monitoring.

### 23.2 Metadata-driven ingestion framework

`Configuration table → ADF Lookup → ForEach source → parameterized ingestion → Bronze → audit/control update → alert`

Know how to store source name, table name, load type, watermark column, target path/table, primary key, schedule, active flag, and last successful watermark.

### 23.3 Streaming architecture

`Kafka / Event Hubs → Structured Streaming → checkpoint → Bronze Delta → Silver processing → Gold aggregates`

Know offsets, event time, watermarks, state, checkpoint recovery, sink idempotency, and monitoring.

### 23.4 CDC and SCD Type 2 architecture

`Source snapshot + CDC events → staging/deduplication → sequence-aware changes → Delta MERGE / CDC application → historical dimension → reconciliation`

Know business keys, sequence ordering, effective dates, current flag, multiple changes per key, late events, and deletes.

### 23.5 Production recovery architecture

`Failure alert → identify failed layer → inspect run/checkpoint/watermark → recover or replay → reconcile → validate downstream → close incident`

### 23.6 Data serving and downstream integration [P1]

- [ ] Gold tables for dashboards, APIs, and downstream batch consumers
- [ ] Databricks SQL warehouses versus Spark jobs
- [ ] Views, materialized views, managed tables, and stable schemas
- [ ] Semantic grain consistency and stable identifiers
- [ ] Incremental downstream delivery
- [ ] Consumer access grants and governed sharing
- [ ] Freshness, filtering, and change-aware exports
- [ ] Cost and query-pattern implications for serving workloads

---
