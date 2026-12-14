# Healthcare Claims Runbook

## Failure classes

- Source unavailable: do not update watermark; retry with bounded backoff.
- Invalid schema/data: quarantine accepted/rejected records; alert data owners.
- Silver failure: keep Bronze available and rerun only the Silver batch.
- MERGE conflict: inspect source duplicates and Delta transaction history.
- Reconciliation mismatch: block downstream publication and compare key totals.
- Unauthorized access: stop job and validate identity/grants before retry.

## Safe rerun

1. Inspect batch status and prior target/audit results.
2. Determine whether Bronze, Silver, dimension, or Gold failed.
3. Preserve or restore the prior checkpoint/watermark state.
4. Use idempotent target operations.
5. Reconcile source, accepted/rejected, target, and Gold counts.
6. Publish only after quality thresholds pass.

## Monitoring

Track job duration, source/target counts, rejected record counts, freshness,
MERGE metrics, Delta history, Spark stage failures, and cloud cost.
