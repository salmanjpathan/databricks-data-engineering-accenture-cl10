/* Problem: find providers whose total is above the overall average. */
CREATE OR REPLACE TEMP VIEW claim_amounts AS
SELECT * FROM VALUES (101,100.0),(101,50.0),(102,25.0),(103,200.0)
AS c(provider_id,amount);

WITH provider_totals AS (
  SELECT provider_id, SUM(amount) AS total_amount
  FROM claim_amounts GROUP BY provider_id
)
SELECT provider_id, total_amount
FROM provider_totals
WHERE total_amount > (SELECT AVG(total_amount) FROM provider_totals)
ORDER BY provider_id;

-- Expected: 101 and 103 depending on amount-level average. Edge: null SUM behavior.
