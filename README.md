<div align="center">

# Databricks Data Engineering Study Hub

**A practical, interview-ready roadmap for Azure Databricks and modern data engineering**

[![Platform](https://img.shields.io/badge/Platform-Azure_Databricks-FF3621?style=for-the-badge&logo=databricks&logoColor=white)](https://azure.microsoft.com/products/databricks/)
[![Spark](https://img.shields.io/badge/Engine-Apache_Spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)](https://spark.apache.org/)
[![Focus](https://img.shields.io/badge/Focus-Data_Engineering-2563EB?style=for-the-badge)](roadmap/01-fundamentals-and-spark.md)

[Start learning](#-choose-your-starting-point) · [View roadmap](#-study-roadmap) · [Practice](#-practice-zone) · [Prepare for interviews](#-interview-preparation)

</div>

---

## Why this repository

This repository turns a complete Databricks data engineering syllabus into focused study material for:

- Building reliable batch and streaming pipelines
- Writing production-quality SQL and PySpark
- Working with Delta Lake, Azure Data Factory, and Unity Catalog
- Understanding Spark internals and performance troubleshooting
- Explaining architecture and recovery decisions in interviews

> **Study scope:** Databricks, Apache Spark, PySpark, SQL, Delta Lake, ingestion, ETL/ELT, orchestration, governance, Azure integration, streaming, testing, and production support.

**Primary objective:** prepare for the Accenture Custom Software Engineer / Databricks Engineer CL10 role while building data engineering knowledge suitable for 3–5 years experience positions.

---

## Choose your starting point

| I want to… | Start here |
|---|---|
| Learn the platform and Spark fundamentals | [Foundations and Apache Spark](roadmap/01-fundamentals-and-spark.md) |
| Improve advanced SQL | [Advanced SQL](roadmap/02-advanced-sql.md) |
| Build and maintain Delta tables | [Delta Lake](roadmap/03-delta-lake.md) |
| Design ingestion pipelines | [Data Ingestion and Azure Integration](roadmap/04-ingestion-and-azure.md) |
| Implement incremental loads, CDC, and SCD | [ETL, Incremental Processing, CDC, and SCD](roadmap/05-etl-incremental-scd.md) |
| Learn streaming patterns | [Structured Streaming](roadmap/06-streaming.md) |
| Study orchestration and governance | [Orchestration and Unity Catalog](roadmap/07-orchestration-governance.md) |
| Diagnose quality and performance issues | [Data Quality and Performance](roadmap/08-quality-performance.md) |
| Understand operations and deployment | [Operations, CI/CD, and Security](roadmap/09-operations-ci-security.md) |
| Practice end-to-end architecture | [Architecture Patterns](roadmap/10-architecture.md) |

---

## How to study

Use the following loop for every important P0 topic:

```text
EXPLAIN  -->  IMPLEMENT  -->  TROUBLESHOOT  -->  DESIGN
    |              |              |                 |
Concepts       Working code     Failure scenario   Trade-offs
```

### Priority levels

| Level | Meaning | Study target |
|---|---|---|
| **P0** | Must master | Interview-ready and production-relevant |
| **P1** | Strong working knowledge | Common projects and scenario questions |
| **P2** | Awareness | Learn when a role or architecture requires it |

The full priority legend and role context are in [Accenture CL10 Preparation](assessment/accenture-cl10.md).

---

## Study roadmap

```mermaid
flowchart LR
    A["PySpark + SQL"] --> B["Spark internals"]
    B --> C["Delta Lake"]
    C --> D["Ingestion"]
    D --> E["ETL + CDC/SCD"]
    E --> F["Performance"]
    F --> G["ADF + Jobs"]
    G --> H["Unity Catalog"]
    H --> I["Streaming"]
    I --> J["CI/CD + Operations"]
    J --> K["Serving + Cost"]
```

Detailed preparation phases:

1. [Preparation Plan](roadmap/11-preparation-plan.md)
2. [PySpark Coding Practice](examples/pyspark/practice-list.md)
3. [Production Scenario Bank](scenarios/production-scenarios.md)
4. [Project Walkthrough Checklist](assessment/project-walkthrough.md)
5. [Final Study Target](roadmap/final-target.md)

---

## Practice zone

| Resource | Purpose |
|---|---|
| [PySpark examples](examples/pyspark/README.md) | DataFrames, windows, joins, JSON, and transformations |
| [SQL examples](examples/sql/README.md) | Advanced joins, CTEs, deduplication, and reconciliation |
| [Delta examples](examples/delta/README.md) | MERGE, time travel, schema evolution, and maintenance |
| [ADF examples](examples/adf/README.md) | Metadata-driven ingestion and pipeline patterns |
| [End-to-end project](projects/README.md) | Portfolio project with architecture, code, tests, and recovery |

Add solved examples using this repeatable format:

> **Problem → Input → Expected output → Implementation → Edge cases → Troubleshooting**

---

## Interview preparation

Start with these high-value areas:

- [ ] Write PySpark transformations and window functions
- [ ] Solve advanced SQL patterns
- [ ] Explain Spark jobs, stages, shuffles, skew, and AQE
- [ ] Implement Delta MERGE and incremental loads
- [ ] Explain SCD Type 1 and Type 2
- [ ] Trace a pipeline from source to Gold
- [ ] Diagnose retries, duplicates, data loss, and failed jobs
- [ ] Discuss security, Unity Catalog, and storage access
- [ ] Present measurable project outcomes

Additional preparation resources:

- [Accenture CL10 assessment preparation](assessment/accenture-cl10.md)
- [Mock assessment questions](assessment/mock-assessment.md)
- [Project walkthrough checklist](assessment/project-walkthrough.md)
- [Production scenario bank](scenarios/production-scenarios.md)

Use the [study progress tracker](progress.md) to record progress against these topics.

---

## Repository map

```text
roadmap/       Topic-based syllabus and design notes
assessment/    Role focus and project interview preparation
scenarios/     Connected production troubleshooting scenarios
examples/      PySpark, SQL, Delta, and ADF practice
projects/      End-to-end portfolio project workspace
resources/     Official documentation references
progress.md    Personal mastery tracker
```

---

## Quick start

1. Open the [Preparation Plan](roadmap/11-preparation-plan.md).
2. Mark each topic in [Study Progress Tracker](progress.md).
3. Complete at least one example for every P0 area.
4. Solve production scenarios by explaining diagnosis, fix, validation, and trade-offs.
5. Prepare one complete project using the [walkthrough checklist](assessment/project-walkthrough.md).
6. Finish with the [official documentation references](resources/official-documentation.md).

<div align="center">

**Study less by memorizing—practice more by building, explaining, and troubleshooting.**

</div>
