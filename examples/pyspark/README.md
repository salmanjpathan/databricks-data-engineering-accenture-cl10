# PySpark Examples

[Back to repository](../../README.md)

Add runnable examples for the topic checklists in [Foundations and Apache Spark](../../roadmap/01-fundamentals-and-spark.md).

## Recommended format

Each example should include:

1. Problem statement
2. Input data
3. Expected output
4. PySpark implementation
5. Edge cases
6. One troubleshooting question

## Labs

| Lab | Topic | Run locally |
|---|---|---|
| [01_dataframe_basics.py](01_dataframe_basics.py) | Schemas and aggregations | Yes |
| [02_filtering_and_transformations.py](02_filtering_and_transformations.py) | Filters and transformations | Yes |
| [03_joins.py](03_joins.py) | Join types and cardinality | Yes |
| [04_aggregations.py](04_aggregations.py) | Conditional aggregation | Yes |
| [05_window_functions.py](05_window_functions.py) | Row number and latest record | Yes |
| [06_deduplication.py](06_deduplication.py) | Deterministic deduplication | Yes |
| [07_nested_json.py](07_nested_json.py) | Structs, arrays, and explode | Yes |
| [08_null_and_data_quality.py](08_null_and_data_quality.py) | Nulls and quarantine | Yes |
| [09_incremental_load.py](09_incremental_load.py) | Watermark filtering | Yes |
| [10_scd_type_1.py](10_scd_type_1.py) | Type 1 replacement | Yes, DataFrame simulation |
| [11_scd_type_2.py](11_scd_type_2.py) | Type 2 history | Yes, DataFrame simulation |
| [12_reconciliation.py](12_reconciliation.py) | Key and amount reconciliation | Yes |
| [13_performance_optimization.py](13_performance_optimization.py) | Explain plans and broadcast | Yes |

## Local setup

```bash
python -m pip install pyspark
python examples/pyspark/01_dataframe_basics.py
```

Run each lab from a terminal with Python and PySpark installed. These labs do not
claim actual cluster, storage, Unity Catalog, or benchmark testing. Databricks
commands requiring Delta or cloud services are identified separately in each lab.
