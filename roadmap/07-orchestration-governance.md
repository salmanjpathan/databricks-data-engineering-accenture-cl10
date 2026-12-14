# Orchestration and Unity Catalog

[Back to roadmap](../README.md)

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

### 14.4 Lakeflow and Declarative Automation
- [ ] Lakeflow Spark Declarative Pipelines replace older DLT terminology in current documentation
- [ ] Declarative Automation Bundles replace older Databricks Asset Bundles terminology
- [ ] Bundle concepts: targets, variables, resources, and environment-specific configuration
- [ ] Separate source code, configuration, and deployment targets
- [ ] Deploy jobs and pipelines through reviewable configuration
- [ ] Validate artifacts and smoke-test a target environment
- [ ] Use service principals or workload identity for automation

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
