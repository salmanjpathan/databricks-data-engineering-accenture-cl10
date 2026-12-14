CREATE OR REPLACE TEMP VIEW daily_claims AS
SELECT * FROM VALUES ('2026-01-01',100),('2026-01-02',50),('2026-01-03',75)
AS d(claim_date,amount);

SELECT claim_date,amount,
 SUM(amount) OVER(ORDER BY claim_date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total
FROM daily_claims ORDER BY claim_date;
