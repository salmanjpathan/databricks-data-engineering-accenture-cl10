# Data Ingestion and Azure Integration

[Back to roadmap](../README.md)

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
