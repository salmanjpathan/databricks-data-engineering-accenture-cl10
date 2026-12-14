"""Lab 12 - source-to-target reconciliation."""
from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.appName("lab-12-reconciliation").getOrCreate()
source = spark.createDataFrame(
    [(1, 100.0), (2, 50.0), (3, 75.0)],
    ["claim_id", "amount"],
)
target = spark.createDataFrame(
    [(1, 100.0), (2, 55.0), (4, 25.0)],
    ["claim_id", "amount"],
)

source_by_key = source.groupBy("claim_id").agg(F.sum("amount").alias("source_amount"))
target_by_key = target.groupBy("claim_id").agg(F.sum("amount").alias("target_amount"))
comparison = source_by_key.join(target_by_key, "claim_id", "full_outer")

comparison = comparison.withColumn(
    "status",
    F.when(F.col("source_amount").isNull(), "only_in_target")
     .when(F.col("target_amount").isNull(), "only_in_source")
     .when(F.col("source_amount") != F.col("target_amount"), "amount_mismatch")
     .otherwise("matched"),
)
comparison.orderBy("claim_id").show(truncate=False)

# Expected: 1 matched, 2 amount_mismatch, 3 only_in_source, 4 only_in_target.
# Use control totals separately. Mistake: compare count only without grain and key checks.
