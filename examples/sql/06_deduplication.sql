CREATE OR REPLACE TEMP VIEW events AS
SELECT * FROM VALUES
(1,'2026-01-01',10),(1,'2026-01-01',20),(2,'2026-01-02',30)
AS e(claim_id,event_date,amount);

WITH ranked AS (
 SELECT *,ROW_NUMBER() OVER(PARTITION BY claim_id ORDER BY event_date DESC,amount DESC) rn
 FROM events
) SELECT claim_id,event_date,amount FROM ranked WHERE rn=1;

-- Add a stable sequence when event_date and amount do not resolve duplicates.
