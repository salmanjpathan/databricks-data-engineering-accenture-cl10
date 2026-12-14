CREATE OR REPLACE TEMP VIEW claim_rows AS
SELECT * FROM VALUES (101,1,100),(101,2,150),(102,3,200),(102,4,125)
AS c(provider_id,claim_id,amount);

WITH ranked AS (
 SELECT *,ROW_NUMBER() OVER(PARTITION BY provider_id ORDER BY amount DESC,claim_id) rn
 FROM claim_rows
) SELECT * FROM ranked WHERE rn<=2 ORDER BY provider_id,rn;
