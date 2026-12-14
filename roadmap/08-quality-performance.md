# Data Quality and Performance

[Back to roadmap](../README.md)

## 16. Data quality, validation, and reconciliation [P0/P1]

### 16.1 Data quality dimensions
- [ ] Completeness
- [ ] Accuracy
- [ ] Validity
- [ ] Consistency
- [ ] Uniqueness
- [ ] Timeliness / freshness
- [ ] Referential integrity

### 16.2 Common rules
- [ ] Mandatory column is not null
- [ ] Business key is unique
- [ ] Valid data type and format
- [ ] Accepted value/domain checks
- [ ] Date range checks
- [ ] Numeric range checks
- [ ] Referential checks
- [ ] Duplicate detection
- [ ] Source-to-target count comparison
- [ ] Amount / quantity / aggregate reconciliation

### 16.3 Handling bad data
- [ ] Fail the pipeline
- [ ] Drop invalid records only when business-approved
- [ ] Quarantine/reject table
- [ ] Rescued data column for schema mismatches
- [ ] Error reason and source lineage
- [ ] Reprocessing corrected records
- [ ] Data-quality thresholds and alerts

### 16.4 Reconciliation patterns
- [ ] Source count vs Bronze count
- [ ] Bronze count vs Silver accepted + rejected count
- [ ] Silver count vs Gold business output
- [ ] Sum/hash/control-total comparisons
- [ ] Key-level mismatch detection
- [ ] Batch ID and load date tracking
- [ ] Reconciliation audit table

---

## 17. Performance tuning and optimization [P0]

### 17.1 Diagnose before tuning
- [ ] Identify slow job, task, stage, and SQL query
- [ ] Inspect Spark UI and physical plan
- [ ] Identify shuffle, skew, spill, GC, input/output bottleneck
- [ ] Check table size, file count, and partition count
- [ ] Establish baseline: runtime, data volume, cost, and output correctness

### 17.2 DataFrame and query optimization
- [ ] Filter early
- [ ] Select only required columns
- [ ] Avoid unnecessary wide transformations
- [ ] Use built-in Spark functions
- [ ] Broadcast genuinely small tables
- [ ] Avoid accidental many-to-many joins
- [ ] Handle skewed keys
- [ ] Use AQE
- [ ] Avoid repeated scans and unnecessary actions
- [ ] Cache only reused datasets and validate benefit

### 17.3 Partitioning and data layout
- [ ] Input partition sizing
- [ ] `repartition` vs `coalesce`
- [ ] Shuffle partitions
- [ ] Partition by a column only when justified by access patterns and cardinality
- [ ] Small-file problem
- [ ] OPTIMIZE / compaction
- [ ] Data skipping
- [ ] Z-Ordering: understand legacy use and when it may not be the best choice
- [ ] Liquid clustering: understand modern data-layout approach and workload suitability
- [ ] Predictive optimization awareness for eligible managed tables

### 17.4 Compute tuning
- [ ] Driver vs worker responsibilities
- [ ] Worker count and autoscaling
- [ ] Cores and task parallelism
- [ ] Executor memory and memory overhead concepts
- [ ] Memory pressure, GC, spill
- [ ] Cluster size should follow measured bottleneck
- [ ] Job compute vs all-purpose compute
- [ ] Photon suitability
- [ ] Runtime selection and compatibility
- [ ] Cost vs runtime trade-off

### 17.5 Classic interview scenario: processing 10 GB with Spark
Be prepared to explain the sizing method, not recite one fixed configuration:
1. Inspect file size, file count, compression, row width, and transformation complexity.
2. Estimate parallelism and choose initial input partitions.
3. Choose a modest worker shape based on available cores and memory.
4. Check task duration, shuffle, spill, skew, and executor utilization in Spark UI.
5. Adjust partitions, join strategy, worker count, and memory based on evidence.
6. Validate runtime, stability, output correctness, and cost.

---
