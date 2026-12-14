# Advanced SQL

[Back to roadmap](../README.md)

## 6. Advanced SQL for Data Engineers [P0]

- [ ] SELECT, WHERE, GROUP BY, HAVING, ORDER BY
- [ ] INNER, LEFT, RIGHT, FULL, CROSS, SELF joins
- [ ] LEFT SEMI and LEFT ANTI joins
- [ ] CTEs and recursive CTE concepts where supported
- [ ] Subqueries and correlated subqueries
- [ ] CASE WHEN and conditional aggregation
- [ ] UNION vs UNION ALL
- [ ] Window functions: ROW_NUMBER, RANK, DENSE_RANK
- [ ] LAG, LEAD, FIRST_VALUE, LAST_VALUE
- [ ] Running totals and rolling calculations
- [ ] Top-N per group
- [ ] Latest record per key
- [ ] Deduplication queries
- [ ] Gaps-and-islands patterns
- [ ] Date/time manipulation
- [ ] NULL behavior and three-valued logic
- [ ] MERGE INTO
- [ ] INSERT, UPDATE, DELETE, TRUNCATE
- [ ] Temporary views and CTE-based transformations
- [ ] Query plans and scan/shuffle awareness
- [ ] Data reconciliation queries

### SQL coding patterns to practice
1. Find the second-highest salary / Nth highest value.
2. Find the latest row for each customer.
3. Remove duplicates while retaining the newest record.
4. Find employees/customers with no matching parent record.
5. Find top 3 products per category.
6. Calculate month-over-month growth.
7. Find consecutive dates / gaps and islands.
8. Compare source and target counts and totals.
9. Identify records inserted, updated, and deleted between snapshots.
10. Implement SCD Type 1/2 logic with `MERGE` or staged SQL operations.

---
