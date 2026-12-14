CREATE OR REPLACE TEMP VIEW source_claims AS
SELECT * FROM VALUES (1,'A'),(2,'B'),(3,'C') AS s(claim_id,status);
CREATE OR REPLACE TEMP VIEW target_claims AS
SELECT * FROM VALUES (1,'A'),(2,'OLD'),(4,'D') AS t(claim_id,status);

SELECT s.claim_id,
 CASE WHEN t.claim_id IS NULL THEN 'INSERT'
      WHEN s.status<>t.status THEN 'UPDATE'
 END AS change_type
FROM source_claims s LEFT JOIN target_claims t USING(claim_id)
WHERE t.claim_id IS NULL OR s.status<>t.status;

SELECT t.claim_id,'DELETE' AS change_type
FROM target_claims t LEFT JOIN source_claims s USING(claim_id)
WHERE s.claim_id IS NULL;
