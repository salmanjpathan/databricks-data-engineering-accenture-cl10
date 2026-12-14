# Delta Lake

[Back to roadmap](../README.md)

## 7. Delta Lake and Delta tables [P0]

### 7.1 Core architecture
- [ ] Delta Lake vs Parquet
- [ ] Delta transaction log: `_delta_log`
- [ ] JSON commit files and checkpoints
- [ ] Add/remove file actions (conceptual understanding)
- [ ] Snapshot and table version
- [ ] ACID transactions
- [ ] Optimistic concurrency control
- [ ] Consistent reads and transaction isolation concepts
- [ ] Schema enforcement
- [ ] Schema evolution

### 7.2 DML and table operations
- [ ] CREATE TABLE and CREATE TABLE AS SELECT
- [ ] INSERT, UPDATE, DELETE
- [ ] MERGE INTO: matched and not-matched clauses
- [ ] When to use overwrite vs append vs merge
- [ ] Conditional overwrite / replace where appropriate
- [ ] Table history and DESCRIBE HISTORY
- [ ] Time travel by version or timestamp
- [ ] RESTORE TABLE
- [ ] VACUUM and retention behavior
- [ ] Table properties and constraints

### 7.3 Performance and maintenance
- [ ] OPTIMIZE and file compaction
- [ ] Auto compaction and optimized writes (where enabled/supported)
- [ ] Data skipping and file statistics
- [ ] Partitioning and partition cardinality
- [ ] Z-Ordering: legacy/workload-dependent technique and limitations
- [ ] Liquid clustering: current table-layout option; understand when it is appropriate
- [ ] Predictive optimization for eligible managed tables
- [ ] Deletion vectors and row-level change behavior
- [ ] Small-file problem
- [ ] Retention design and safe VACUUM practices

### 7.4 Delta production scenarios
- [ ] Duplicate source keys cause MERGE errors or incorrect results
- [ ] Concurrent writes create transaction conflicts
- [ ] Accidental DELETE or UPDATE requires recovery
- [ ] VACUUM affects historical-file availability
- [ ] Schema change breaks downstream consumers
- [ ] MERGE rewrites too many files
- [ ] Table grows due to retention and file accumulation
- [ ] Need to compare two table versions

---
