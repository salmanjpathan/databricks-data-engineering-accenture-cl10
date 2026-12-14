# Databricks Data Engineering Master Map

> **GitHub-ready Data Engineering syllabus tailored to the Accenture Databricks Engineer / Custom Software Engineer role context shared by the user.**
>
> Focus: Databricks, Apache Spark, PySpark, SQL, Delta Lake, ingestion, ETL/ELT, batch and streaming, orchestration, governance, performance tuning, Azure integration, and production support.
>
> **Scope deliberately excludes:** Machine Learning, GenAI, LLM applications, data science, Databricks Apps, and broad BI development. Databricks SQL is included only where it supports data engineering, transformations, validation, and downstream data delivery.

---

## 1. How to use this roadmap

This is a **knowledge map**, not a requirement to memorize every bullet. For each important topic, aim to reach four levels:

1. **Explain:** Describe what it is, why it exists, and when to use it.
2. **Implement:** Write working PySpark/SQL or configure the Databricks feature.
3. **Troubleshoot:** Diagnose failures, data issues, and performance problems.
4. **Design:** Choose an appropriate production approach and explain trade-offs.

### Priority legend

- **P0 – Must master:** Highest value for a Databricks Data Engineer interview and day-to-day delivery.
- **P1 – Strong working knowledge:** Common in production engineering and scenario-based interviews.
- **P2 – Awareness / role-dependent:** Learn when the project architecture or job description requires it.

### Recommended order

`Spark + PySpark + SQL → Delta Lake → Ingestion + Incremental Loads → ETL + SCD/CDC → Performance → Jobs/ADF → Unity Catalog → Streaming → Testing/CI-CD → Production Operations`

---

## 2. Accenture role focus and preparation map

The role context shared was **Accenture Custom Software Engineer / Databricks Engineer, CL10 India**. Prepare to demonstrate practical engineering ability rather than only platform definitions.

| Assessment / interview area shared earlier | What to prepare |
|---|---|
| Databricks concepts | Workspace, compute, notebooks, Spark, Delta Lake, Auto Loader, Jobs, Unity Catalog, performance |
| Advanced SQL | Joins, CTEs, window functions, deduplication, aggregations, query logic, data validation |
| PySpark | DataFrame transformations, joins, windows, null handling, aggregations, reading/writing data |
| Project discussion | End-to-end architecture, ingestion, incremental processing, SCD Type 2, failure handling, optimization |
| Scenario questions | Slow jobs, duplicates, schema changes, failed pipelines, data skew, reconciliation, recovery |

### Assessment format previously shared

The assessment information shared for `ACN_HackerRank_Databricks Engineer_CL10_India` had these sections. Use the invitation as the final authority if the format changes.

| Section | Questions | Time shared | Preparation focus |
|---|---:|---:|---|
| Databricks I | 3 | 3 minutes | Quick concept recognition and fundamentals |
| Databricks II | 4 | 20 minutes | Databricks features, Delta, ingestion, architecture and scenarios |
| Databricks III | 2 | 2 minutes | Rapid concept checks |
| SQL (Advanced) | 1 | 25 minutes | Query logic, joins, window functions, edge cases |
| PySpark (Basic) | 1 | 40 minutes | DataFrame coding, transformations, joins, aggregation and correctness |

The assessment instructions you shared also stated that sections cannot be revisited after moving forward and unused time rolls into the next section. Practice reading each section's instructions carefully and budget time accordingly.

**Interview expectation:** Be able to explain a concept, show how you implemented it, describe a production issue, and justify the solution. Do not claim hands-on experience with a feature unless you have actually used it.

---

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

## 8. Data ingestion and connectivity [P0]

### 8.1 Source types
- [ ] Relational databases: SQL Server, Azure SQL, PostgreSQL, Oracle, etc.
- [ ] Cloud object storage: ADLS Gen2, S3, GCS
- [ ] File transfer: SFTP/FTP and landing zones
- [ ] REST APIs
- [ ] Enterprise applications and SAP (project-dependent)
- [ ] Message systems: Kafka and Azure Event Hubs
- [ ] Existing data warehouses and lake platforms

### 8.2 File ingestion
- [ ] CSV, JSON, Parquet, Avro, ORC, text
- [ ] Explicit schema vs schema inference
- [ ] Header, delimiter, quote, escape, multiline options
- [ ] Compression formats
- [ ] Bad records and corrupt-record handling
- [ ] Schema drift
- [ ] File arrival patterns and file readiness
- [ ] File naming conventions and folder layout
- [ ] Duplicate file delivery
- [ ] Small-file ingestion

### 8.3 Auto Loader
- [ ] What Auto Loader solves
- [ ] `cloudFiles` source
- [ ] Directory listing vs file notification modes
- [ ] Schema inference and schema location
- [ ] Schema hints
- [ ] Schema evolution modes
- [ ] Rescued data column
- [ ] Checkpoint location and file discovery state
- [ ] Restart and recovery behavior
- [ ] Exactly-once file processing semantics and their boundaries
- [ ] Auto Loader vs COPY INTO
- [ ] Auto Loader vs direct Spark file read

### 8.4 Other ingestion methods
- [ ] COPY INTO: use cases and incremental file loading
- [ ] JDBC ingestion and partitioned reads
- [ ] REST API ingestion, pagination, throttling and retry
- [ ] Kafka / Event Hubs ingestion
- [ ] Lakeflow Connect: awareness of managed connectors and supported sources
- [ ] Batch snapshot ingestion
- [ ] Full load vs incremental load

---

## 9. Azure integration for Azure Databricks [P0/P1]

### 9.1 ADLS Gen2
- [ ] Storage account and container structure
- [ ] Hierarchical namespace
- [ ] RBAC vs ACLs
- [ ] Managed identity / service principal access
- [ ] Unity Catalog storage credentials and external locations
- [ ] Secure storage access patterns
- [ ] File paths, mounts (legacy awareness), and Unity Catalog volumes
- [ ] Private endpoints, firewall, DNS, and network connectivity concepts

### 9.2 Azure Data Factory (ADF)
- [ ] Linked services and datasets
- [ ] Integration Runtime concepts
- [ ] Copy Activity
- [ ] Lookup, ForEach, If Condition, Execute Pipeline
- [ ] Databricks Notebook Activity
- [ ] Parameters and variables
- [ ] Dynamic content and expressions
- [ ] Pipeline dependencies and trigger types
- [ ] Schedule, tumbling-window, and event triggers
- [ ] Retry, timeout, concurrency and failure handling
- [ ] Metadata-driven ingestion using control/config tables
- [ ] Watermark-based incremental extraction
- [ ] ADF vs Databricks Jobs: orchestration trade-offs

### 9.3 Other Azure services
- [ ] Azure Key Vault for secrets
- [ ] Microsoft Entra ID identities and service principals
- [ ] Azure DevOps Repos and Pipelines
- [ ] Azure Monitor and Log Analytics
- [ ] Azure Event Hubs as a streaming source
- [ ] Azure networking and private connectivity fundamentals

---

## 10. ETL/ELT and Medallion architecture [P0]

### 10.1 Bronze layer
- [ ] Raw ingestion and source fidelity
- [ ] Append vs overwrite decisions
- [ ] Ingestion metadata: source file, ingestion timestamp, batch ID, source system
- [ ] Schema handling and malformed records
- [ ] Replay and traceability
- [ ] Minimal transformation principle

### 10.2 Silver layer
- [ ] Data type standardization
- [ ] Null handling and validation
- [ ] Deduplication
- [ ] Standardization and cleansing
- [ ] Business-key validation
- [ ] CDC application
- [ ] SCD handling where appropriate
- [ ] Quarantine/reject tables
- [ ] Referential checks

### 10.3 Gold layer
- [ ] Business-level aggregations
- [ ] Fact and dimension tables
- [ ] Star schema
- [ ] Data marts and curated datasets
- [ ] KPI calculations and business rules
- [ ] Serving tables for BI/analytics consumers
- [ ] Refresh strategy and downstream SLAs

### 10.4 Design questions
- [ ] What belongs in Bronze vs Silver vs Gold?
- [ ] Should a transformation be full-refresh or incremental?
- [ ] How are schema changes propagated?
- [ ] How are failed records isolated?
- [ ] How do you reprocess a historical date or source partition?
- [ ] How do you validate completeness across layers?

---

## 11. Incremental loads, watermarks, CDC, and idempotency [P0]

### 11.1 Incremental ingestion patterns
- [ ] Full load vs incremental load
- [ ] Watermark column design
- [ ] Last successful watermark storage
- [ ] High-watermark and low-watermark boundaries
- [ ] Handling timestamp precision and boundary duplicates
- [ ] Composite watermark / compound keys
- [ ] Source tables without reliable update timestamps
- [ ] Snapshot-based comparison
- [ ] Hash-based change detection
- [ ] Control tables and audit tables

### 11.2 CDC
- [ ] What CDC captures
- [ ] Insert, update, delete events
- [ ] Log-based CDC concepts
- [ ] Event sequence / LSN / source ordering
- [ ] Duplicate and out-of-order events
- [ ] Tombstones and delete propagation
- [ ] Snapshot + CDC bootstrap
- [ ] CDC replay and retention
- [ ] Applying CDC to Delta tables
- [ ] Change Data Feed (CDF): reading Delta table changes

### 11.3 Idempotency and correctness
- [ ] At-least-once vs exactly-once processing
- [ ] Idempotent batch design
- [ ] Deterministic merge keys
- [ ] Deduplication by business key and event sequence
- [ ] Safe retry after partial failure
- [ ] Atomicity boundaries
- [ ] Checkpoints vs business audit/control tables
- [ ] Source-to-target reconciliation
- [ ] Late-arriving and out-of-order data

---

## 12. SCD and dimensional data engineering [P0]

### 12.1 SCD types
- [ ] SCD Type 0: retain original value
- [ ] SCD Type 1: overwrite current value
- [ ] SCD Type 2: preserve history with new version rows
- [ ] SCD Type 3: limited previous-value history (awareness)
- [ ] When to use each type

### 12.2 SCD Type 2 implementation
- [ ] Business/natural key
- [ ] Surrogate key
- [ ] Attribute comparison or hash comparison
- [ ] Effective start and end timestamps
- [ ] Current-record flag
- [ ] Expire old record and insert new version
- [ ] Staging source changes before MERGE
- [ ] Multiple changes for the same key in one batch
- [ ] Late-arriving changes and retroactive correction
- [ ] Duplicate source keys and deterministic ordering
- [ ] Delete handling
- [ ] Validation: one current row per business key

### 12.3 Data modeling
- [ ] Fact vs dimension tables
- [ ] Define fact-table grain
- [ ] Transaction, periodic snapshot, and accumulating snapshot facts
- [ ] Star vs snowflake schema
- [ ] Surrogate vs natural keys
- [ ] Degenerate dimensions
- [ ] Slowly changing dimensions
- [ ] Late-arriving facts and dimensions
- [ ] Unknown/inferred dimension members
- [ ] Referential integrity and fact-to-dimension key resolution

---

## 13. Structured Streaming and Kafka [P1]

### 13.1 Structured Streaming
- [ ] Streaming DataFrame basics
- [ ] Source, transformation, and sink
- [ ] Micro-batch execution
- [ ] Trigger types and processing-time trigger
- [ ] Output modes: append, update, complete (where supported)
- [ ] Checkpointing
- [ ] Streaming query lifecycle
- [ ] `foreachBatch`
- [ ] Stream-static join
- [ ] Stream-stream join
- [ ] Stateful vs stateless transformations

### 13.2 Event-time processing
- [ ] Event time vs processing time
- [ ] Watermarks
- [ ] Late-arriving events
- [ ] Windowed aggregations
- [ ] Stateful deduplication
- [ ] State-store growth and cleanup
- [ ] Handling out-of-order data

### 13.3 Kafka / Event Hubs
- [ ] Topic, partition, offset, broker
- [ ] Producer and consumer
- [ ] Consumer groups
- [ ] Partition key and ordering
- [ ] Offset management
- [ ] Consumer lag
- [ ] Parallelism and partition count
- [ ] Schema compatibility concepts
- [ ] Replay and retention
- [ ] Dead-letter/quarantine pattern

### 13.4 Streaming reliability scenarios
- [ ] Query restart and checkpoint recovery
- [ ] Checkpoint path must be unique to a query
- [ ] Duplicate writes to downstream Delta tables
- [ ] Kafka lag increases
- [ ] Processing rate falls below input rate
- [ ] State store grows too large
- [ ] Schema changes break parsing
- [ ] Replay after code or logic correction
- [ ] Exactly-once source/sink guarantees vs end-to-end business idempotency

---

## 14. Lakeflow pipelines and Databricks orchestration [P0/P1]

> Current documentation uses **Lakeflow pipelines** for declarative batch and streaming ETL. Older material and projects may use **Delta Live Tables (DLT)** or DLT terminology. Understand the concepts and recognize the older name.

### 14.1 Lakeflow pipelines
- [ ] Declarative vs procedural ETL
- [ ] Pipeline definition and dependencies
- [ ] Batch and streaming pipeline concepts
- [ ] Streaming tables
- [ ] Materialized views (data engineering use cases)
- [ ] Flows and pipeline execution
- [ ] Data quality expectations
- [ ] Fail, drop, and quarantine-style quality handling (understand implementation options)
- [ ] Pipeline event log and troubleshooting
- [ ] Pipeline configuration and deployment

### 14.2 Lakeflow Jobs (Jobs / Workflows)
- [ ] Job and task concepts
- [ ] Notebook, Python, wheel, SQL, pipeline task types (availability-dependent)
- [ ] Task dependencies and DAG
- [ ] Parameters and dynamic values
- [ ] Schedules and triggers
- [ ] If/else and For each control flow where applicable
- [ ] Retries, timeouts, notifications
- [ ] Job concurrency and queueing
- [ ] Job clusters / task compute / serverless options
- [ ] Repair run and rerun behavior
- [ ] Job run history and task logs

### 14.3 Choosing an execution pattern
- [ ] Notebook + Lakeflow Jobs
- [ ] Python wheel/package + Lakeflow Jobs
- [ ] Lakeflow pipelines for declarative ETL
- [ ] ADF orchestrating Databricks workloads
- [ ] External orchestrator integration
- [ ] Choose based on dependency management, maintainability, monitoring, and operational ownership

---

## 15. Unity Catalog and data governance [P1]

### 15.1 Object hierarchy
- [ ] Metastore
- [ ] Catalog
- [ ] Schema
- [ ] Table and view
- [ ] Function
- [ ] Volume
- [ ] Managed vs external table
- [ ] Managed vs external volume

### 15.2 Storage and access
- [ ] Storage credential
- [ ] External location
- [ ] Cloud identity and service principal / managed identity
- [ ] `USE CATALOG`, `USE SCHEMA`, `SELECT`, `MODIFY`, `CREATE` privileges
- [ ] Ownership and grants
- [ ] Group-based access control
- [ ] Workspace-catalog binding
- [ ] Least privilege
- [ ] Secrets management

### 15.3 Governance capabilities
- [ ] Data lineage
- [ ] Auditability and access history
- [ ] Row filters and column masks (conceptual and use-case awareness)
- [ ] Sensitive data and PII handling
- [ ] Data discovery and ownership
- [ ] Data retention and lifecycle
- [ ] Delta Sharing awareness for governed data exchange

### 15.4 Troubleshooting access
- [ ] User can enter workspace but cannot query a table
- [ ] Job identity differs from interactive user identity
- [ ] Missing catalog/schema usage grants
- [ ] External location or storage credential issue
- [ ] Cloud RBAC/ACL issue
- [ ] Workspace binding restriction

---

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

## 18. Compute and cluster management [P1]

- [ ] All-purpose vs job compute
- [ ] Cluster creation and configuration
- [ ] Driver and worker node types
- [ ] Number of workers and autoscaling range
- [ ] Cores, memory, and memory overhead
- [ ] Runtime and library dependencies
- [ ] Access mode and security implications
- [ ] Cluster policies
- [ ] Auto-termination
- [ ] Pools and startup optimization where supported
- [ ] Photon-enabled compute
- [ ] Serverless vs classic compute decision factors
- [ ] Compute cost and DBU awareness
- [ ] Workload isolation and shared-cluster considerations

---

## 19. Monitoring, logging, and production support [P0/P1]

### 19.1 Observability
- [ ] Job run status and duration
- [ ] Pipeline event logs
- [ ] Spark UI and executor metrics
- [ ] Structured application logs
- [ ] Input/output row counts
- [ ] Data freshness and SLA monitoring
- [ ] Streaming input rate, processing rate, and lag
- [ ] Error rate and rejected-record count
- [ ] Compute utilization and cost
- [ ] Alerting and incident routing

### 19.2 Production support
- [ ] Classify source, ingestion, transformation, storage, orchestration, and access failures
- [ ] Read stack traces and Spark errors
- [ ] Identify failed task and failed stage
- [ ] Retry transient failures only when safe
- [ ] Avoid blind reruns of non-idempotent pipelines
- [ ] Repair individual tasks where appropriate
- [ ] Reprocess affected data range
- [ ] Reconcile after recovery
- [ ] Document root cause and preventive action
- [ ] Maintain runbooks

### 19.3 Common incidents
- [ ] Job failed because source was unavailable
- [ ] ADF succeeded but target data was incomplete
- [ ] Databricks job failed after 70% processing
- [ ] Duplicate records after rerun
- [ ] Missing records due to incorrect watermark update
- [ ] Bad schema deployment
- [ ] Executor/driver OOM
- [ ] Streaming job lag or checkpoint failure
- [ ] Unauthorized table or storage access
- [ ] SLA breach due to slow upstream dependency

---

## 20. Reliability, recovery, and disaster recovery [P1]

- [ ] Idempotent pipeline design
- [ ] Checkpoint vs watermark vs audit table
- [ ] Retry and backoff strategy
- [ ] Atomic write strategy
- [ ] Partial failure and restartability
- [ ] Safe reruns and duplicate prevention
- [ ] Delta time travel and RESTORE limitations
- [ ] VACUUM and retention considerations
- [ ] Backfill and replay strategy
- [ ] Source retention and replay capability
- [ ] Recovery point objective (RPO)
- [ ] Recovery time objective (RTO)
- [ ] Workspace/region recovery concepts
- [ ] Backup and restore validation
- [ ] Business continuity and operational runbooks

---

## 21. CI/CD, Git, testing, and code quality [P1]

### 21.1 Development workflow
- [ ] Git repository and branch strategy
- [ ] Pull requests and code reviews
- [ ] Databricks Git folders
- [ ] Notebook vs Python module/package organization
- [ ] Configuration outside business logic
- [ ] Environment-specific settings
- [ ] Dependency and library management
- [ ] Secrets must not be committed to source control

### 21.2 Deployment
- [ ] Azure DevOps or GitHub Actions concepts
- [ ] Deploy dev → test → production
- [ ] Job and pipeline deployment
- [ ] Declarative Automation Bundles (older name: Databricks Asset Bundles) awareness
- [ ] Service principal / workload identity for automation
- [ ] Environment variables and target configuration
- [ ] Deployment validation and smoke tests
- [ ] Rollback strategy

### 21.3 Testing
- [ ] Unit tests for transformation functions
- [ ] PySpark DataFrame tests
- [ ] Schema tests
- [ ] Data-quality tests
- [ ] Integration tests with Delta tables
- [ ] MERGE and SCD Type 2 tests
- [ ] Incremental-load boundary tests
- [ ] Duplicate and null edge cases
- [ ] Late-arriving data tests
- [ ] Regression tests
- [ ] Performance benchmark tests
- [ ] Test data isolation and cleanup

---

## 22. Security and networking for data engineers [P1]

- [ ] Authentication vs authorization
- [ ] User, group, service principal, and managed identity
- [ ] Unity Catalog permissions
- [ ] Storage RBAC and ACLs
- [ ] Secrets management and Azure Key Vault
- [ ] Avoid hardcoded credentials
- [ ] Encrypt data in transit and at rest
- [ ] Private endpoints and network restrictions (conceptual)
- [ ] Least-privilege access
- [ ] PII and sensitive data handling
- [ ] Audit and access review
- [ ] Production vs non-production separation

---

## 23. End-to-end architecture patterns [P0/P1]

### 23.1 Batch ingestion architecture

`Source DB / API / Files → ADF or ingestion process → ADLS Gen2 → Bronze Delta → Silver Delta → Gold Delta → BI / downstream consumers`

Know the purpose of every layer, the control tables, watermark handling, retry behavior, reconciliation, and monitoring.

### 23.2 Metadata-driven ingestion framework

`Configuration table → ADF Lookup → ForEach source → parameterized ingestion → Bronze → audit/control update → alert`

Know how to store source name, table name, load type, watermark column, target path/table, primary key, schedule, active flag, and last successful watermark.

### 23.3 Streaming architecture

`Kafka / Event Hubs → Structured Streaming → checkpoint → Bronze Delta → Silver processing → Gold aggregates`

Know offsets, event time, watermarks, state, checkpoint recovery, sink idempotency, and monitoring.

### 23.4 CDC and SCD Type 2 architecture

`Source snapshot + CDC events → staging/deduplication → sequence-aware changes → Delta MERGE / CDC application → historical dimension → reconciliation`

Know business keys, sequence ordering, effective dates, current flag, multiple changes per key, late events, and deletes.

### 23.5 Production recovery architecture

`Failure alert → identify failed layer → inspect run/checkpoint/watermark → recover or replay → reconcile → validate downstream → close incident`

---

## 24. Scenario bank: production problems and connected topics

Use these to practice explaining the problem, diagnosing root cause, implementing the fix, and validating the result.

### A. Architecture and ingestion
1. Design a Bronze/Silver/Gold pipeline for multiple source systems. — Medallion, Delta, ingestion, data modeling.
2. Ingest 100 source tables using one reusable framework. — Metadata tables, ADF, dynamic parameters, concurrency.
3. Source has no reliable update timestamp. — CDC, snapshots, hashes, reconciliation.
4. REST API uses pagination and rate limits. — API ingestion, retry, checkpoint, idempotency.
5. Source file is delivered twice. — Auto Loader, checkpointing, deduplication, file identity.
6. File schema changes unexpectedly. — Explicit schema, schema evolution, rescued data, contracts.
7. File arrives before upload is complete. — Atomic delivery, readiness checks, ingestion design.
8. Source is unavailable during scheduled load. — Retry, durable landing, SLA, recovery.

### B. Spark and PySpark
9. Spark job becomes slow after data volume grows. — Spark UI, shuffle, skew, partitions, AQE.
10. One task runs much longer than others. — Skew, partition distribution, salting, skew join.
11. Driver crashes during collect. — Driver memory, distributed processing, avoid collect.
12. Executor OOM occurs during join. — Join strategy, broadcast, partition size, memory.
13. Job has excessive shuffle. — Wide transformations, join plan, aggregation, partitioning.
14. Job creates too many tiny tasks. — Input partitions, coalesce, file sizing.
15. Python UDF slows down transformation. — Native functions, serialization overhead, Pandas UDF trade-offs.
16. Join results have more rows than expected. — Join cardinality, duplicate keys, profiling.
17. Nulls change aggregation results. — SQL null semantics, fill/validation, business rules.
18. Need latest record per business key. — Window functions, ordering, deduplication.

### C. Delta Lake and incremental processing
19. MERGE fails because source has duplicate keys. — Deduplicate and sequence source before merge.
20. Incremental pipeline creates duplicate records after retry. — Idempotency, stable keys, merge, audit.
21. Watermark is advanced before write completes. — Atomicity, control table sequencing, retry design.
22. Two writers modify the same Delta table. — Concurrency, optimistic transactions, retry strategy.
23. Accidental delete must be reversed. — History, time travel, RESTORE, retention limits.
24. VACUUM removes files needed for older versions. — Retention, time travel, safe maintenance.
25. MERGE becomes slow as table grows. — File layout, pruning, clustering, rewrite analysis.
26. Need to identify inserts, updates, and deletes since last run. — CDC, CDF, source sequence.
27. Source updates arrive out of order. — Event sequence, deduplication, late event correction.
28. Schema change breaks downstream pipeline. — Schema contract, compatibility, evolution strategy.

### D. SCD and data modeling
29. Customer address changes but history must be preserved. — SCD Type 2, effective dates, current flag.
30. Multiple changes for one key arrive in one batch. — Ordering, staging, deduplication, multiple versions.
31. Fact arrives before dimension. — Unknown member, inferred dimension, late-arriving dimension.
32. Dimension record is deleted at source. — Soft delete, end dating, downstream rules.
33. Need to correct historical attributes. — Retroactive SCD, reprocessing, auditability.
34. Fact-to-dimension counts do not reconcile. — Grain, keys, referential integrity, validation.

### E. Streaming
35. Kafka input rate exceeds Spark processing rate. — Lag, partitions, throughput, compute, micro-batch tuning.
36. Streaming query restarts after failure. — Checkpoint, offsets, state recovery.
37. Late events arrive beyond expected delay. — Watermarks, allowed lateness, business policy.
38. State store grows continuously. — Stateful operations, watermark, state cleanup.
39. Duplicate events are written to Delta. — Checkpoint, event ID, idempotent sink.
40. Kafka partitions are unevenly loaded. — Partition key, skew, producer distribution.
41. Need to replay historical events. — Offsets, retention, replay, deduplication.
42. Streaming schema changes. — Parsing, schema compatibility, checkpoint-safe rollout.

### F. Governance, orchestration, and production
43. Job can see workspace but cannot read a table. — Identity, Unity Catalog grants, workspace binding.
44. Databricks can read but cannot write to ADLS. — Storage credential, external location, RBAC/ACL.
45. ADF succeeds but Databricks output is incomplete. — End-to-end checks, row counts, status contracts.
46. Job is launched twice concurrently. — Concurrency, idempotency, run control.
47. Pipeline fails after Bronze but before Silver. — Layer restart, checkpoints, deterministic transforms.
48. Production deployment breaks schema. — CI/CD, contracts, integration tests, rollback.
49. Business reports incorrect totals. — Reconciliation, aggregation grain, duplicate records.
50. Monthly compute cost increases. — Usage metrics, cluster sizing, idle compute, query optimization.
51. SLA is missed due to upstream dependency. — Dependency monitoring, freshness, alerting, escalation.
52. Need to prove no records were lost. — Control totals, audit table, offsets, reconciliation.

---

## 25. Project walkthrough checklist

Be ready to explain one end-to-end project clearly. Use this structure:

1. **Business problem:** What did the platform/reporting process need to solve?
2. **Sources:** Which databases, files, APIs, or streams supplied data?
3. **Architecture:** Explain the data flow and why each service was selected.
4. **Ingestion:** Explain batch/streaming, full/incremental, and metadata handling.
5. **Bronze:** Explain raw landing, audit fields, and replay.
6. **Silver:** Explain cleansing, deduplication, CDC, SCD, and quality checks.
7. **Gold:** Explain business tables, aggregations, and data model.
8. **Orchestration:** Explain ADF, Databricks Jobs, dependencies, parameters, retries.
9. **Performance:** Explain partitioning, joins, shuffle, Spark UI, file layout, and actual tuning performed.
10. **Security:** Explain identities, permissions, and secret handling.
11. **Monitoring:** Explain logs, alerts, counts, SLA, and failure notification.
12. **Recovery:** Explain rerun, checkpoint, watermark, idempotency, and reconciliation.
13. **Impact:** State only measurable results you can substantiate.

### Project-specific questions to prepare
- Why did you choose this architecture?
- Why Bronze, Silver, and Gold?
- How did you perform incremental loads?
- How did you handle duplicates and late-arriving data?
- How did you implement SCD Type 2?
- How did you prevent data loss during failures?
- How did you validate source-to-target data?
- What was the biggest Spark performance issue?
- What did you inspect in Spark UI?
- How did you secure ADLS and Databricks access?
- How were jobs scheduled and monitored?

---

## 26. Must-know PySpark coding practice list [P0]

- [ ] Read CSV with explicit schema
- [ ] Read JSON with nested structure
- [ ] Write DataFrame to Delta
- [ ] Filter records by date range
- [ ] Handle nulls and invalid values
- [ ] Remove duplicates using `dropDuplicates`
- [ ] Keep latest record using `row_number`
- [ ] Perform inner and left joins
- [ ] Find unmatched records using left anti join
- [ ] Perform conditional aggregation
- [ ] Explode array of structs
- [ ] Parse nested JSON
- [ ] Use lag/lead to compare records
- [ ] Calculate running totals
- [ ] Implement incremental load using watermark
- [ ] Implement SCD Type 1
- [ ] Implement SCD Type 2 using Delta MERGE
- [ ] Reconcile two DataFrames
- [ ] Quarantine invalid records
- [ ] Handle schema evolution
- [ ] Explain a join's physical plan
- [ ] Fix a skewed join
- [ ] Optimize partition count

---

## 27. Mastery tracker

Use these labels when maintaining your own progress:

- [ ] **Not started** – I have not studied the topic.
- [ ] **Learning** – I can explain the basic concept.
- [ ] **Practicing** – I can implement it with guidance.
- [ ] **Interview ready** – I can explain and code it independently.
- [ ] **Production ready** – I can troubleshoot it and make design decisions.

### Priority tracker

| Area | Priority | Expected level |
|---|---|---|
| Spark architecture and execution | P0 | Interview ready / Production ready |
| PySpark transformations and windows | P0 | Interview ready |
| Advanced SQL | P0 | Interview ready |
| Delta Lake and MERGE | P0 | Production ready |
| Incremental loads and watermarks | P0 | Production ready |
| SCD Type 1/2 and CDC | P0 | Production ready |
| ADF and metadata-driven ingestion | P0/P1 | Interview ready |
| Auto Loader and file ingestion | P0/P1 | Interview ready |
| Spark performance and troubleshooting | P0 | Interview ready / Production ready |
| Medallion architecture | P0 | Interview ready |
| Lakeflow Jobs / orchestration | P1 | Interview ready |
| Unity Catalog | P1 | Working knowledge |
| Structured Streaming / Kafka | P1 | Working knowledge to interview ready |
| CI/CD and testing | P1 | Working knowledge |
| Monitoring and recovery | P1 | Interview ready |
| Advanced networking / DR | P2 | Awareness unless JD requires more |

---

## 28. Suggested preparation plan for this role

### Phase 1 — Coding and fundamentals
- Spark architecture, DataFrames, transformations/actions
- PySpark joins, aggregations, windows, nulls, nested data
- Advanced SQL and query patterns
- Delta Lake basics and MERGE

### Phase 2 — Core data engineering
- Medallion architecture
- Full vs incremental loads
- Watermark/control tables
- SCD Type 1 and Type 2
- CDC and idempotency
- Auto Loader and file ingestion
- ADF orchestration and metadata-driven design

### Phase 3 — Senior-style troubleshooting
- Spark UI and `explain()`
- Shuffle, skew, partitions, AQE, joins
- Delta conflicts and file maintenance
- Failure recovery and reconciliation
- Data quality and schema evolution

### Phase 4 — Platform production knowledge
- Lakeflow Jobs and pipelines
- Unity Catalog and identity
- CI/CD, testing, Git
- Monitoring, alerts, retries, SLAs
- Streaming and Kafka fundamentals

**Study method:** For every P0 topic, prepare one definition, one implementation example, one failure scenario, and one trade-off. This is more useful than memorizing isolated definitions.

---

## 29. Official documentation and references

Use Azure Databricks documentation as the primary reference for this role. Check the page for cloud-specific availability, access-mode requirements, runtime compatibility, and preview status before implementing a feature.

- [Azure Databricks documentation](https://learn.microsoft.com/en-us/azure/databricks/)
- [Data engineering with Databricks](https://learn.microsoft.com/en-us/azure/databricks/data-engineering)
- [Choose an ETL approach on Azure Databricks](https://learn.microsoft.com/en-us/azure/databricks/data-engineering/choose-etl-approach)
- [Build your first ETL pipeline](https://learn.microsoft.com/en-us/azure/databricks/getting-started/starter-journey/build-first-pipeline/)
- [What is Auto Loader?](https://learn.microsoft.com/en-us/azure/databricks/ingestion/auto-loader/)
- [What is Unity Catalog?](https://learn.microsoft.com/en-us/azure/databricks/data-governance/unity-catalog/)
- [Optimization recommendations on Azure Databricks](https://learn.microsoft.com/en-us/azure/databricks/optimizations/)
- [Diagnose performance issues using the Spark UI](https://learn.microsoft.com/en-us/azure/databricks/optimizations/spark-ui-guide/)
- [Apache Spark overview on Azure Databricks](https://learn.microsoft.com/en-us/azure/databricks/spark/)
- [Prepare and process data with Azure Databricks – Microsoft Learn](https://learn.microsoft.com/en-us/training/paths/azure-databricks-data-engineer-prepare-process-data/)
- [Azure Data Factory documentation](https://learn.microsoft.com/en-us/azure/data-factory/)

---

## 30. Final target

For this role, prioritize the ability to **write PySpark and SQL, build reliable Delta pipelines, implement incremental processing and SCD logic, understand Spark execution, tune performance, orchestrate workloads, and troubleshoot production failures**.

Do not spend equal time on every platform feature. Master the P0 topics first, then build working knowledge of P1 topics and study P2 topics when the job description or project requires them.
