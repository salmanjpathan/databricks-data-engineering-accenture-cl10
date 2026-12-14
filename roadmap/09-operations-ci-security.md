# Operations, CI/CD, and Security

[Back to roadmap](../README.md)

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

## 22.1 Cost optimization [P1]

- [ ] Establish a baseline for runtime, DBUs, storage, scans, and downstream cost
- [ ] Right-size clusters from measured utilization
- [ ] Use job compute or serverless where workload patterns justify it
- [ ] Configure autoscaling and auto-termination based on actual usage
- [ ] Avoid repeated full scans and unnecessary caching
- [ ] Compact small files and reduce shuffle
- [ ] Choose partitioning and clustering from real query patterns
- [ ] Separate interactive development from scheduled production workloads
- [ ] Monitor idle time, failed reruns, and expensive historical scans

---
