/* Problem: keep the latest record per claim_id. */
CREATE OR REPLACE TEMP VIEW claim_updates AS
SELECT * FROM VALUES
(1,'2026-01-01','submitted'),(1,'2026-01-03','approved'),(2,'2026-01-02','denied')
AS c(claim_id,updated_at,status);

WITH ranked AS (
  SELECT *, ROW_NUMBER() OVER(PARTITION BY claim_id ORDER BY updated_at DESC) rn
  FROM claim_updates
)
SELECT claim_id,updated_at,status FROM ranked WHERE rn=1 ORDER BY claim_id;

-- Edge: add sequence/in-file offset tie-breakers for duplicate timestamps.
