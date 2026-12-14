# Healthcare Claims Architecture

## Scope

The system ingests fictional CSV claims and provider snapshots, standardizes
Silver data, applies provider SCD Type 2 history, and publishes Gold aggregates.

## Layer responsibilities

### Landing and Bronze
- Capture source file identity and batch ID
- Preserve raw values and corruption/rescue fields where supported
- Add ingestion timestamp and source metadata
- Write append-only where feasible

### Silver
- Validate required fields and positive amounts
- Normalize identifiers and status values
- Quarantine rejected rows
- Deduplicate deterministic business keys

### Dimension and Gold
- Maintain provider SCD Type 2 history
- Join claims to provider keys
- Produce provider-claim aggregates
- Add audit and reconciliation records

## Control tables

Track pipeline name, source, batch ID, status, source count, target count,
accepted count, rejected count, watermark, start/end time, and error summary.

Do not advance a successful watermark until target writes and reconciliation
requirements complete.
