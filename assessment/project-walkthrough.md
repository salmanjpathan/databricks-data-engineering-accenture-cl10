# Project Walkthrough

[Back to roadmap](../README.md)

## 25. Project walkthrough checklist

Be ready to explain one end-to-end project clearly. Use this structure:

1. **Business problem:** What did the platform/reporting process need to solve?
2. **Sources:** Which databases, files, APIs, or streams supplied data?
3. **Architecture:** Explain the data flow and why each service was selected.
4. **Ingestion:** Explain batch/streaming, full/incremental, and metadata handling.
5. **Bronze:** Explain raw landing, audit fields, and replay.
6. **Silver:** Explain cleansing, deduplication, CDC, SCD, and quality checks.
7. **Gold:** Explain business tables, aggregations, and data model.
8. **Orchestration:** Explain ADF, Databricks Jobs, dependencies, parameters, retries.
9. **Performance:** Explain partitioning, joins, shuffle, Spark UI, file layout, and actual tuning performed.
10. **Security:** Explain identities, permissions, and secret handling.
11. **Monitoring:** Explain logs, alerts, counts, SLA, and failure notification.
12. **Recovery:** Explain rerun, checkpoint, watermark, idempotency, and reconciliation.
13. **Impact:** State only measurable results you can substantiate.

### Project-specific questions to prepare
- Why did you choose this architecture?
- Why Bronze, Silver, and Gold?
- How did you perform incremental loads?
- How did you handle duplicates and late-arriving data?
- How did you implement SCD Type 2?
- How did you prevent data loss during failures?
- How did you validate source-to-target data?
- What was the biggest Spark performance issue?
- What did you inspect in Spark UI?
- How did you secure ADLS and Databricks access?
- How were jobs scheduled and monitored?

---
