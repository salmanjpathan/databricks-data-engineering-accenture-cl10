/* Databricks SQL SCD Type 2 template; execute as a transaction/job using Delta MERGE. */
-- MERGE INTO catalog.schema.provider_dimension target
-- USING provider_updates source
-- ON target.provider_id=source.provider_id AND target.is_current=true
-- WHEN MATCHED AND target.provider_name<>source.provider_name THEN
--   UPDATE SET effective_to=CURRENT_DATE(),is_current=false
-- WHEN NOT MATCHED THEN
--   INSERT (provider_id,provider_name,effective_from,effective_to,is_current)
--   VALUES(source.provider_id,source.provider_name,CURRENT_DATE(),NULL,true);

-- This basic template is not safe for multiple source changes for the same key.
-- Deduplicate/order changes and insert the final versions using a staging step.
