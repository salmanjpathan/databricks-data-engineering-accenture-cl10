"""Lab 13 - explain, broadcast decision, and partitioning."""
from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.appName("lab-13-performance").getOrCreate()
claims = spark.range(1, 10001).toDF("provider_id").withColumn(
    "amount", (F.col("provider_id") % 7).cast("double")
)
providers = spark.range(1, 101).toDF("provider_id").withColumn(
    "provider_name", F.concat(F.lit("Provider "), F.col("provider_id"))
)

broadcast_join = claims.join(F.broadcast(providers), "provider_id", "left")
broadcast_join.explain(mode="simple")

result = (broadcast_join
          .filter(F.col("provider_id") <= 100)
          .select("provider_id", "provider_name", "amount")
          .groupBy("provider_id", "provider_name")
          .agg(F.sum("amount").alias("total_amount")))
result.show(5, truncate=False)

# Practice: inspect the physical plan for BroadcastHashJoin. Only broadcast a
# genuinely small dimension. Diagnose skew and shuffle in Spark UI before tuning.
