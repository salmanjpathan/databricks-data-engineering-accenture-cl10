# Delta Lake Examples

[Back to repository](../../README.md)

Add Delta Lake examples for the topics in [Delta Lake](../../roadmap/03-delta-lake.md).

Cover table creation, merge behavior, time travel, schema evolution, constraints, and maintenance operations.

## Lab index

| Lab | Requirement |
|---|---|
| [Create and write](delta_labs.sql) | Databricks SQL or Spark SQL |
| [MERGE upsert](delta_labs.sql) | Delta table |
| [SCD Type 1](delta_labs.sql) | Delta MERGE |
| [SCD Type 2](delta_labs.sql) | Delta MERGE |
| [Schema enforcement/evolution](delta_labs.sql) | Unity Catalog or DBFS/tmp availability |
| [Time travel and restore](delta_labs.sql) | Table history and retention |
| [Maintenance](delta_labs.sql) | Runtime permissions and table support |
| [Liquid clustering](delta_labs.sql) | Runtime/table support must be verified |
| [Change Data Feed](delta_labs.sql) | Table property support and runtime compatibility |

Additional topics to implement in Databricks:

1. Append and overwrite
2. Conditional overwrite
3. Constraints
4. Concurrent write conflicts
5. Idempotent retries
6. Optimized writes
7. Deletion vectors
8. Predictive optimization awareness
9. Descriptive history inspection

Feature availability changes by Databricks Runtime, workspace mode, and table type. Verify a feature in the target environment before production use.
