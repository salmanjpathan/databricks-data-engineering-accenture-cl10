# End-to-End Projects

[Back to repository](../README.md)

Use this folder for a complete, portfolio-quality data engineering project.

## Minimum project structure

- Architecture diagram
- Source and target contracts
- Bronze, Silver, and Gold transformations
- Incremental load and reconciliation logic
- Databricks Jobs or Lakeflow configuration
- Unity Catalog and security design
- Tests and CI/CD configuration
- Runbook and recovery procedure
- Measured performance and cost results

Validate the project against the [project walkthrough checklist](../assessment/project-walkthrough.md).

## Fictional healthcare claims project

This project uses fictional claims and provider data. No real patient or provider
records are included. It demonstrates a realistic Azure Databricks data platform,
but cloud, Databricks, and ADF components have not been executed unless explicitly
documented by the learner.

```mermaid
flowchart LR
    A["CSV / REST / SQL source"] --> B["Azure Data Factory"]
    B --> C["ADLS Gen2 landing"]
    C --> D["Bronze Delta"]
    D --> E["PySpark validation"]
    E --> F["Silver Delta"]
    F --> G["CDC + SCD Type 2"]
    G --> H["Gold Delta"]
    H --> I["Databricks SQL / downstream"]
    J["Metadata + control tables"] --> B
    K["Lakeflow Jobs"] --> D
    K --> E
    K --> G
```

## Execution labels

| Component | Executable locally | Azure | Databricks |
|---|---|---|---|
| Sample data and DataFrame transformations | Yes | No | Yes |
| Delta format examples | Optional local with Delta dependencies | No | Yes |
| ADF pipeline and metadata framework | No | Yes | Databricks activity optional |
| Unity Catalog objects | No | No | Yes |
| Lakeflow Jobs/DAB | No | No | Yes |
| Databricks SQL reporting | No | No | Yes |

## Project files

- [Architecture](healthcare_claims/architecture.md)
- [Data contracts](healthcare_claims/data_contracts.md)
- [Sample claims](healthcare_claims/data/claims.csv)
- [Sample providers](healthcare_claims/data/providers.csv)
- [Bronze transformation](healthcare_claims/notebooks/01_bronze_ingest.py)
- [Silver transformation](healthcare_claims/notebooks/02_silver_transform.py)
- [SCD Type 2 example](healthcare_claims/notebooks/03_scd_type_2.py)
- [Reconciliation](healthcare_claims/notebooks/04_reconciliation.py)
- [Configuration](healthcare_claims/config/pipeline_config.json)
- [Test cases](healthcare_claims/tests/test_transformations.py)
- [Runbook](healthcare_claims/runbook.md)

## Project goals

- Ingest claims and providers from a fictional source.
- Preserve raw Bronze records with source and ingestion audit fields.
- Standardize IDs and amounts in Silver.
- Quarantine invalid provider and claim records.
- Produce provider history using SCD Type 2.
- Generate provider and claim facts for downstream reporting.
- Track batch status, row counts, and reconciliation.
- Define retry, rerun, monitoring, security, and CI/CD procedures.
