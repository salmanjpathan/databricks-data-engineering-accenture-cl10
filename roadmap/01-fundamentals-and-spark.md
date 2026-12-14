# Foundations and Apache Spark

[Back to roadmap](../README.md)

## 3. Databricks fundamentals and architecture [P0]

### 3.1 Platform basics
- [ ] What Databricks is and where it fits in a data platform
- [ ] Lakehouse architecture
- [ ] Data lake vs data warehouse vs lakehouse
- [ ] ETL vs ELT
- [ ] Batch vs micro-batch vs streaming
- [ ] Separation of storage and compute
- [ ] Open formats and Delta Lake
- [ ] Medallion architecture: Bronze, Silver, Gold
- [ ] Data pipeline lifecycle: source → ingest → transform → store → serve
- [ ] Databricks Runtime and runtime compatibility

### 3.2 Workspace and platform objects
- [ ] Account vs workspace
- [ ] Workspace, notebooks, folders, Git folders
- [ ] Compute resources and SQL warehouses (data-engineering usage)
- [ ] Jobs and task resources
- [ ] Catalog Explorer
- [ ] Unity Catalog metastore, catalog, schema, table, view, volume
- [ ] Workspace permissions vs data permissions
- [ ] Development, test, and production workspace strategy

### 3.3 Control plane, compute plane, and cloud storage
- [ ] Control plane vs compute plane
- [ ] Classic compute vs serverless compute at a conceptual level
- [ ] Driver and worker nodes
- [ ] Databricks compute accessing cloud object storage
- [ ] Network connectivity between Databricks and Azure resources
- [ ] Identity-based access to cloud storage

---

## 4. Apache Spark architecture and internals [P0]

### 4.1 Execution model
- [ ] Spark application and SparkSession
- [ ] Driver, executors, cores, memory
- [ ] Jobs, stages, tasks, DAG
- [ ] Transformations vs actions
- [ ] Lazy evaluation
- [ ] Narrow vs wide transformations
- [ ] Shuffle: why it happens and its cost
- [ ] Task scheduling and parallelism
- [ ] Partitioning and partition count
- [ ] Data locality (conceptual understanding)
- [ ] Serialization and JVM/Python boundary

### 4.2 Spark optimization internals
- [ ] Catalyst optimizer: logical and physical plans
- [ ] `explain()` and reading execution plans
- [ ] Adaptive Query Execution (AQE)
- [ ] Shuffle partition coalescing
- [ ] Skew join handling
- [ ] Dynamic partition pruning / dynamic file pruning (understand when applicable)
- [ ] Predicate pushdown
- [ ] Column pruning
- [ ] Broadcast exchange and broadcast joins
- [ ] Whole-stage code generation (conceptual understanding)
- [ ] Photon: what it accelerates and when it may help

### 4.3 Spark UI troubleshooting
- [ ] Jobs, Stages, Tasks, SQL, Storage, Executors tabs
- [ ] Identify the slowest stage
- [ ] Compare task duration distribution
- [ ] Identify long-tail tasks and skew
- [ ] Inspect shuffle read/write
- [ ] Inspect spill to memory/disk
- [ ] Inspect executor failures and GC time
- [ ] Inspect input/output size
- [ ] Distinguish CPU, memory, network, and I/O bottlenecks

### 4.4 Common Spark failures
- [ ] Driver out of memory
- [ ] Executor out of memory
- [ ] Fetch failures
- [ ] Executor lost / task failures
- [ ] Excessive shuffle
- [ ] Data skew and straggler tasks
- [ ] Too many small tasks
- [ ] Too few partitions
- [ ] Large collect / collect-to-driver mistakes
- [ ] Long garbage-collection time
- [ ] Disk spill
- [ ] Slow source or sink I/O

---

## 5. PySpark programming mastery [P0]

### 5.1 DataFrame fundamentals
- [ ] `SparkSession`
- [ ] Read/write DataFrames
- [ ] Explicit schema with `StructType` and `StructField`
- [ ] `select`, `selectExpr`, `withColumn`, `drop`, `alias`
- [ ] `filter` / `where`
- [ ] `when` / `otherwise`
- [ ] `cast` and type conversion
- [ ] `withColumnRenamed`
- [ ] `distinct` and `dropDuplicates`
- [ ] `limit`, `orderBy`, `sort`
- [ ] `union` and `unionByName`
- [ ] `lit`, `col`, `expr`

### 5.2 Nulls, strings, dates, and complex data
- [ ] `isNull`, `isNotNull`, `fillna`, `dropna`
- [ ] Null-safe comparisons
- [ ] String functions: trim, upper/lower, split, regexp, substring
- [ ] Date/timestamp parsing and formatting
- [ ] Date arithmetic and timestamp differences
- [ ] Time-zone awareness
- [ ] Arrays, maps, and structs
- [ ] `explode`, `posexplode`, `explode_outer`
- [ ] Nested JSON parsing with `from_json` and schema definitions
- [ ] Handling malformed and corrupt records

### 5.3 Joins and aggregations
- [ ] Inner, left, right, full outer joins
- [ ] Left semi and left anti joins
- [ ] Self joins
- [ ] Join on multiple columns
- [ ] Handling duplicate column names after joins
- [ ] `groupBy` and `agg`
- [ ] Conditional aggregation
- [ ] `countDistinct`, sums, averages, min/max
- [ ] Pivot and unpivot patterns
- [ ] Broadcast joins
- [ ] Join cardinality and duplicate-key impact

### 5.4 Window functions
- [ ] `Window.partitionBy` and `orderBy`
- [ ] `row_number`, `rank`, `dense_rank`
- [ ] `lag` and `lead`
- [ ] Running totals
- [ ] Moving averages
- [ ] First and last value
- [ ] Latest record per business key
- [ ] Deduplication using window functions
- [ ] Window frame: rows vs range

### 5.5 Advanced PySpark engineering
- [ ] Built-in functions vs Python UDFs
- [ ] Pandas UDF / vectorized UDF: use cases and limitations
- [ ] Avoiding unnecessary UDFs
- [ ] `repartition` vs `coalesce`
- [ ] `cache` vs `persist` vs checkpoint
- [ ] Avoiding repeated actions and recomputation
- [ ] Avoiding `collect()` on large data
- [ ] Reusable transformation functions
- [ ] Modular code and configuration-driven transformations
- [ ] Exception handling and structured logging

---
