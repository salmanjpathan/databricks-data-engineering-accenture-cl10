# Azure Data Factory Examples

[Back to repository](../../README.md)

Add metadata-driven ADF example definitions and parameter contracts for [Data Ingestion and Azure Integration](../../roadmap/04-ingestion-and-azure.md).

## Metadata contract

| Column | Example |
|---|---|
| source_name | claims |
| source_type | sql/csv/rest |
| source_system | claims_api |
| object_name | claims |
| load_type | incremental/full |
| watermark_column | updated_at |
| target_table | claims_silver |
| primary_key | claim_id |
| active | true |
| schedule_group | hourly |

## Pipeline pattern

1. Lookup active source records.
2. ForEach source item with bounded parallelism.
3. Copy or invoke ingestion activity.
4. Run Databricks notebook/job with source and target parameters.
5. Read pipeline status and reconcile output.
6. Update the successful watermark only after validation.
7. Alert on failure and preserve enough audit context for rerun.

This is a design template. Fabricated pipeline JSON should not be represented as deployed infrastructure.
