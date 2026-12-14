/* Problem: return each claim and provider name; retain unmatched claims. */
CREATE OR REPLACE TEMP VIEW claims AS
SELECT * FROM VALUES (1,101),(2,102),(3,999) AS c(claim_id,provider_id);
CREATE OR REPLACE TEMP VIEW providers AS
SELECT * FROM VALUES (101,'North Clinic'),(102,'East Clinic') AS p(provider_id,provider_name);

/* Expected: claim 3 provider_name is NULL. */
SELECT c.claim_id, c.provider_id, p.provider_name
FROM claims c LEFT JOIN providers p ON c.provider_id=p.provider_id
ORDER BY c.claim_id;

-- Edge: profile provider_id uniqueness before joining.
