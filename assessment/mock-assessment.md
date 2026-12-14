# Mock Accenture CL10 Databricks Assessment

[Back to preparation](accenture-cl10.md)

These are original practice questions, not copied assessment questions. The employer invitation is the final authority for the actual format.

## 3-minute Databricks I questions

1. Which component runs Spark application logic and coordinates tasks?
   A. Worker node B. Driver C. Cloud storage D. Unity Catalog
2. A narrow transformation does not require which operation for the most basic case?
   A. DataFrame API B. Shuffle C. Lazy evaluation D. A filter
3. Which Delta feature identifies table versions and supports restore?
   A. Vault B. Transaction history C. Mount D. Notebook
4. Which statement describes lazy evaluation?
   A. Spark executes immediately B. Transformations form a plan until an action C. Data is always cached D. Shuffle is disabled
5. Which object provides governed data object hierarchy?
   A. Unity Catalog B. ADLS ACL C. Spark UI D. ADF

## 20-minute Databricks II scenarios

6. A MERGE source contains duplicate business keys. What is the first fix?
   A. Add Z-ordering B. Deduplicate and sequence the source C. VACUUM D. Increase retries
7. A job advances a watermark, but the Silver write fails. Which design reduces duplicate/lost data?
   A. Update watermark with the transaction commit B. Retry append C. Disable checks D. Delete Bronze
8. Two writers update the same Delta table and receive a conflict. Which is not a guaranteed fix?
   A. Serialize/reduce conflicts B. Retry idempotent operation C. VACUUM D. Change predicates/configuration
9. Auto Loader restarts after a failure. Which state should recover file discovery?
   A. Source folder only B. Checkpoint and schema location C. Spark UI D. Cluster policies
10. Unity Catalog grants are correct but cloud storage also fails. Which likely layer is missing?
   A. Storage credential/external location/cloud IAM B. Spark shuffle C. Z-ordering D. Schema evolution

## 2-minute rapid concepts

11. repartition vs coalesce: which is more likely to increase partitions?
12. Which Delta operation compact small files?
13. Which join is appropriate for a small dimension with evidence that it fits broadcast limits?
14. Which operation guarantees a Spark action? collect, write, count, show.
15. What is a checkpoint used for in streaming?

## Advanced SQL practice

16. Given events(claim_id, updated_at, status), write SQL to keep the newest row per claim.
17. Find the top 3 claims by amount for each provider.
18. Produce a running monthly total.
19. Compare source and target counts and amounts by provider.
20. Show SQL SCD2 closure logic for a provider_name change.

## Basic PySpark practice

21. Read a CSV with an explicit schema and filter amounts greater than zero.
22. Join claims to providers and detect unmatched claims.
23. Keep the latest row per claim using row_number.
24. Reconcile two DataFrames by claim_id.
25. Implement a safe incremental filter using a timestamp watermark.

## Senior scenario follow-ups

26. A Spark job is slow after data volume increases. What evidence do you collect first?
27. One task is much slower than the others. Which likely issue and checks should you consider?
28. An executor OOM occurs during a join. What join and partition evidence matters?
29. A Kafka stream falls behind. How do you distinguish producer, partition, state, and compute problems?
30. A production rerun writes duplicates. How do you prevent and clean the records?

## Answer key

1. B — driver. 2. B — shuffle. 3. B — transaction history. 4. B — lazy plan. 5. A — Unity Catalog.
6. B. 7. A. 8. C. 9. B. 10. A.
11. repartition is explicit and supports both increases and equal-sized partitions; coalesce generally reduces partitions.
12. OPTIMIZE.
13. broadcast join for a genuinely small dimension.
14. All are actions, but count/write/show are discussed; collect is not preferred for large data.
15. streaming offsets and state recovery.

16–25: use the SQL/PySpark example labs as expected solutions. Verify null handling, duplicate keys, tie-breakers, and output schema.
26: baseline volume, runtime, physical plan, stages/tasks, shuffle/spill, data layout, and source/sink I/O.
27: skew/partition distribution; inspect task-duration distribution and key cardinality.
28: join strategy/cardinality, broadcast threshold, executor memory, partition size, and duplicate keys.
29: producer distribution, Kafka lag/partitions, processing rate, state size, and cluster throughput.
30: stable natural/surrogate keys, dedupe before write, merge/transaction, batch ID, audit, and reconciliations.
