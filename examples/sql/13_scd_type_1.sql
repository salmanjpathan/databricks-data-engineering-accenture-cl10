/* Databricks SQL MERGE template. Verify catalog/schema and table prerequisites. */
-- CREATE TABLE catalog.schema.provider_dimension (...);
-- CREATE OR REPLACE TEMP VIEW provider_updates AS SELECT ...;
-- MERGE INTO catalog.schema.provider_dimension target
-- USING provider_updates source
-- ON target.provider_id = source.provider_id
-- WHEN MATCHED THEN UPDATE SET *
-- WHEN NOT MATCHED THEN INSERT *;
