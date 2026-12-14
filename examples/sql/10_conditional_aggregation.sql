CREATE OR REPLACE TEMP VIEW claim_status AS
SELECT * FROM VALUES (101,'approved',100),(101,'denied',40),(102,'approved',75)
AS c(provider_id,status,amount);

SELECT provider_id,
 SUM(CASE WHEN status='approved' THEN amount ELSE 0 END) approved_amount,
 SUM(CASE WHEN status='denied' THEN 1 ELSE 0 END) denied_count
FROM claim_status GROUP BY provider_id;
