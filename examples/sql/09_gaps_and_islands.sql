CREATE OR REPLACE TEMP VIEW service_dates AS
SELECT * FROM VALUES ('2026-01-01'),('2026-01-02'),('2026-01-04')
AS d(service_date);

WITH normalized AS (
 SELECT CAST(service_date AS DATE) service_date FROM service_dates
), numbered AS (
 SELECT service_date,
        DATE_SUB(service_date, ROW_NUMBER() OVER(ORDER BY service_date)) AS island
 FROM normalized
) SELECT MIN(service_date) start_date,MAX(service_date) end_date,COUNT(*) consecutive_days
FROM numbered GROUP BY island ORDER BY start_date;
