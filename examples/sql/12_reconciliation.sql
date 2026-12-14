CREATE OR REPLACE TEMP VIEW source_counts AS
SELECT * FROM VALUES (101,2,150.0),(102,1,75.0) AS s(provider_id,row_count,total_amount);
CREATE OR REPLACE TEMP VIEW target_counts AS
SELECT * FROM VALUES (101,2,150.0),(102,2,75.0),(103,1,20.0) AS t(provider_id,row_count,total_amount);

SELECT COALESCE(s.provider_id,t.provider_id) provider_id,
 s.row_count source_count,t.row_count target_count,
 s.total_amount source_total,t.total_amount target_total,
 CASE WHEN s.provider_id IS NULL THEN 'ONLY_TARGET'
      WHEN t.provider_id IS NULL THEN 'ONLY_SOURCE'
      WHEN s.row_count<>t.row_count OR s.total_amount<>t.total_amount THEN 'MISMATCH'
      ELSE 'MATCH' END status
FROM source_counts s FULL OUTER JOIN target_counts t USING(provider_id);
