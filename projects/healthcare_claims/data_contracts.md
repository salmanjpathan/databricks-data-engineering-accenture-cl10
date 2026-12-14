# Data Contracts

## Claims

| Column | Type | Rule |
|---|---|---|
| claim_id | string | required, unique within source batch |
| patient_id | string | required; fictional identifier |
| provider_id | string | required, referentially validate |
| service_date | date | required, not in the future |
| amount | decimal(12,2) | not null, greater than or equal to zero |
| status | string | submitted, approved, denied, or rejected |

## Providers

| Column | Type | Rule |
|---|---|---|
| provider_id | string | required, stable business key |
| provider_name | string | required |
| region | string | required nonempty |
| updated_at | timestamp | required and ordered before applying changes |

## Outputs

Gold output is grouped by provider_id and month. Count and sum fields must
reconcile to accepted Silver claims for the batch.
