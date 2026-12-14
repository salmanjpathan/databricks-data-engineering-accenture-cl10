# Accenture CL10 Preparation

[Back to roadmap](../README.md)

## 1. How to use this roadmap

This is a **knowledge map**, not a requirement to memorize every bullet. For each important topic, aim to reach four levels:

1. **Explain:** Describe what it is, why it exists, and when to use it.
2. **Implement:** Write working PySpark/SQL or configure the Databricks feature.
3. **Troubleshoot:** Diagnose failures, data issues, and performance problems.
4. **Design:** Choose an appropriate production approach and explain trade-offs.

### Priority legend

- **P0 — Must master:** Highest value for a Databricks Data Engineer interview and day-to-day delivery.
- **P1 — Strong working knowledge:** Common in production engineering and scenario-based interviews.
- **P2 — Awareness / role-dependent:** Learn when the project architecture or job description requires it.

### Recommended order

`Spark + PySpark + SQL → Delta Lake → Ingestion + Incremental Loads → ETL + SCD/CDC → Performance → Jobs/ADF → Unity Catalog → Streaming → Testing/CI-CD → Production Operations`

---

## 2. Accenture role focus and preparation map

The role context shared was **Accenture Custom Software Engineer / Databricks Engineer, CL10 India**. Prepare to demonstrate practical engineering ability rather than only platform definitions.

| Assessment / interview area shared earlier | What to prepare |
|---|---|
| Databricks concepts | Workspace, compute, notebooks, Spark, Delta Lake, Auto Loader, Jobs, Unity Catalog, performance |
| Advanced SQL | Joins, CTEs, window functions, deduplication, aggregations, query logic, data validation |
| PySpark | DataFrame transformations, joins, windows, null handling, aggregations, reading/writing data |
| Project discussion | End-to-end architecture, ingestion, incremental processing, SCD Type 2, failure handling, optimization |
| Scenario questions | Slow jobs, duplicates, schema changes, failed pipelines, data skew, reconciliation, recovery |

### Assessment format previously shared

The assessment information shared for `ACN_HackerRank_Databricks Engineer_CL10_India` had these sections. Use the invitation as the final authority if the format changes.

| Section | Questions | Time shared | Preparation focus |
|---|---:|---:|---|
| Databricks I | 3 | 3 minutes | Quick concept recognition and fundamentals |
| Databricks II | 4 | 20 minutes | Databricks features, Delta, ingestion, architecture and scenarios |
| Databricks III | 2 | 2 minutes | Rapid concept checks |
| SQL (Advanced) | 1 | 25 minutes | Query logic, joins, window functions, edge cases |
| PySpark (Basic) | 1 | 40 minutes | DataFrame coding, transformations, joins, aggregation and correctness |

The assessment instructions you shared also stated that sections cannot be revisited after moving forward and unused time rolls into the next section. Practice reading each section's instructions carefully and budget time accordingly.

**Interview expectation:** Be able to explain a concept, show how you implemented it, describe a production issue, and justify the solution. Do not claim hands-on experience with a feature unless you have actually used it.

## Timed practice resources

- [Mock assessment questions](mock-assessment.md)
- [PySpark coding practice](../examples/pyspark/practice-list.md)
- [Advanced SQL practice](../examples/sql/README.md)
- [Production scenarios](../scenarios/production-scenarios.md)

The actual employer invitation takes precedence if the format or timing changes.

---
