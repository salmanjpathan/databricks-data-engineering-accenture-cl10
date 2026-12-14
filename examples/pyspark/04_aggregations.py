"""Lab 04 - conditional aggregation."""
from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.appName("lab-04-aggregations").getOrCreate()
claims = spark.createDataFrame(
    [(101, "approved", 100.0), (101, "denied", 40.0),
     (102, "approved", 75.0), (102, "approved", 25.0)],
    ["provider_id", "status", "amount"],
)

summary = claims.groupBy("provider_id").agg(
    F.count("*").alias("claim_count"),
    F.sum(F.when(F.col("status") == "approved", F.col("amount")).otherwise(0)).alias("approved_amount"),
    F.sum(F.when(F.col("status") == "denied", 1).otherwise(0)).alias("denied_count"),
)
summary.orderBy("provider_id").show(truncate=False)

# Expected: 101 has approved_amount 100.0 and denied_count 1; 102 100.0 and 0.
# Edge: null status. Mistakes: SUM of booleans, non-null-safe conditions.
