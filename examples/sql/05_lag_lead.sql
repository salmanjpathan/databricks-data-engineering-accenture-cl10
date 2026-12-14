CREATE OR REPLACE TEMP VIEW monthly_claims AS
SELECT * FROM VALUES ('2026-01',100.0),('2026-02',125.0),('2026-03',110.0)
AS m(month_start,amount);

SELECT month_start,amount,
 LAG(amount) OVER(ORDER BY month_start) AS prior_amount,
 amount-LAG(amount) OVER(ORDER BY month_start) AS change_amount
FROM monthly_claims ORDER BY month_start;
