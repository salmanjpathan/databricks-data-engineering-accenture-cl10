/* Prerequisite: run in Azure Databricks with a supported SQL warehouse or Spark SQL.
   Replace <catalog> and <schema> before execution. Commands are templates, not
   a claim that every feature is enabled in every runtime. */

-- Lab 1: create
-- CREATE TABLE <catalog>.<schema>.claims_delta (
--   claim_id BIGINT, provider_id INT, amount DECIMAL(10,2),
--   status STRING, updated_at TIMESTAMP
-- ) USING DELTA;

-- Lab 2: append and overwrite
-- INSERT INTO <catalog>.<schema>.claims_delta VALUES (...);
-- INSERT OVERWRITE TABLE <catalog>.<schema>.claims_delta VALUES (...);

-- Lab 3: MERGE upsert
-- MERGE INTO <catalog>.<schema>.claims_delta t
-- USING source_claims s ON t.claim_id=s.claim_id
-- WHEN MATCHED THEN UPDATE SET *
-- WHEN NOT MATCHED THEN INSERT *;

-- Lab 4: SCD Type 1
-- MERGE INTO <catalog>.<schema>.provider_dim t
-- USING provider_updates s ON t.provider_id=s.provider_id
-- WHEN MATCHED AND t.provider_name<>s.provider_name THEN UPDATE SET *
-- WHEN NOT MATCHED THEN INSERT *;

-- Lab 5: SCD Type 2
-- Use a staging step to close matched current rows and insert new versions.
-- MERGE INTO <catalog>.<schema>.provider_dim t
-- USING provider_updates s
-- ON t.provider_id=s.provider_id AND t.is_current=true
-- WHEN MATCHED AND t.provider_name<>s.provider_name THEN
--   UPDATE SET effective_to=CURRENT_DATE(),is_current=false;

-- A separate INSERT step supplies the new source version. Deduplicate source
-- changes and validate exactly one current row per business key.

-- Lab 6: schema enforcement
-- CREATE TABLE ... USING DELTA
-- TBLPROPERTIES ('delta.feature.allowColumnDefaults'='supported');
-- Schema mismatch behavior is controlled by writer settings and evolution mode.

-- Lab 7: time travel
-- DESCRIBE HISTORY <catalog>.<schema>.claims_delta;
-- SELECT * FROM <catalog>.<schema>.claims_delta VERSION AS OF 1;
-- SELECT * FROM <catalog>.<schema>.claims_delta TIMESTAMP AS OF '2026-01-01';
-- RESTORE TABLE <catalog>.<schema>.claims_delta TO VERSION AS OF 1;

-- Lab 8: maintenance
-- OPTIMIZE <catalog>.<schema>.claims_delta;
-- VACUUM <catalog>.<schema>.claims_delta RETAIN 168 HOURS;

-- Lab 9: liquid clustering, when supported
-- CREATE TABLE ... USING DELTA
-- CLUSTER BY (provider_id, updated_at);
-- ALTER TABLE ... CLUSTER BY (provider_id);

-- Lab 10: Z-ordering is legacy/workload-dependent
-- OPTIMIZE <catalog>.<schema>.claims_delta ZORDER BY (provider_id);

-- Lab 11: Change Data Feed
-- ALTER TABLE <catalog>.<schema>.claims_delta
-- SET TBLPROPERTIES (delta.enableChangeDataFeed=true);
-- SELECT * FROM table_changes('<catalog>.<schema>.claims_delta', 2);

-- Lab 12: constraints
-- ALTER TABLE <catalog>.<schema>.claims_delta
-- ADD CONSTRAINT positive_amount CHECK (amount >= 0);

-- Lab 13: concurrent writers
-- Expect concurrent append conflict handling to depend on table partitions,
-- predicates, isolation, and operations. Retry only idempotent transactions.

-- Lab 14: idempotent retry
-- MERGE on a stable business key and batch_id. Persist load status only after
-- target commit succeeds. Avoid appending without deduplication.
