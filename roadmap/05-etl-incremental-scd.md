# ETL, Incremental Processing, CDC, and SCD

[Back to roadmap](../README.md)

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
