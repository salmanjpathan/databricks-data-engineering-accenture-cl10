# SQL Examples

[Back to repository](../../README.md)

Add executable SQL examples for the patterns in [Advanced SQL](../../roadmap/02-advanced-sql.md).

## Recommended format

Each example should include setup data, the query, expected output, and variations that test nulls, duplicates, or empty inputs.

## SQL practice bank

| Exercise | Skill |
|---|---|
| [01_complex_join.sql](01_complex_join.sql) | Inner, outer, semi, and anti joins |
| [02_cte_and_subquery.sql](02_cte_and_subquery.sql) | CTE and correlated subquery |
| [03_row_number.sql](03_row_number.sql) | Latest record |
| [04_ranking.sql](04_ranking.sql) | ROW_NUMBER, RANK, DENSE_RANK |
| [05_lag_lead.sql](05_lag_lead.sql) | Event comparison |
| [06_deduplication.sql](06_deduplication.sql) | Deterministic deduplication |
| [07_top_n_per_group.sql](07_top_n_per_group.sql) | Partitioned top-N |
| [08_running_total.sql](08_running_total.sql) | Rolling totals |
| [09_gaps_and_islands.sql](09_gaps_and_islands.sql) | Consecutive date groups |
| [10_conditional_aggregation.sql](10_conditional_aggregation.sql) | Pivot-style aggregation |
| [11_incremental_compare.sql](11_incremental_compare.sql) | Insert/update/delete comparison |
| [12_reconciliation.sql](12_reconciliation.sql) | Source-to-target control checks |
| [13_scd_type_1.sql](13_scd_type_1.sql) | MERGE upsert |
| [14_scd_type_2.sql](14_scd_type_2.sql) | MERGE historical dimensions |

Each file contains setup statements, an expected-output section, the solution, edge cases, and interview follow-ups.
