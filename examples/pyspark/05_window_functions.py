"""Lab 05 - ranking and latest record."""
from pyspark.sql import SparkSession, functions as F, Window

spark = SparkSession.builder.appName("lab-05-windows").getOrCreate()
claims = spark.createDataFrame(
    [(1, "A", "2026-01-01", 100), (2, "A", "2026-02-01", 120),
     (3, "B", "2026-01-15", 80), (4, "B", "2026-02-15", 90)],
    ["claim_id", "provider_id", "event_date", "amount"],
)

window = Window.partitionBy("provider_id").orderBy(F.col("event_date").desc())
latest = claims.withColumn("rn", F.row_number().over(window)).filter(F.col("rn") == 1)
latest.select("provider_id", "claim_id", "event_date", "amount").orderBy("provider_id").show()

# Expected: one row per provider. Edge: exact duplicate keys require a deterministic
# sequence/ingestion timestamp tie-breaker. Follow-ups: ROW_NUMBER vs RANK vs DENSE_RANK.
