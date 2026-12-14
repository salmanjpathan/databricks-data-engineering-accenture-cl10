"""Lab 02 - filtering and transformations."""
from pyspark.sql import SparkSession, functions as F, types as T

spark = SparkSession.builder.appName("lab-02-transformations").getOrCreate()
schema = T.StructType([
    T.StructField("claim_id", T.IntegerType(), False),
    T.StructField("status", T.StringType(), True),
    T.StructField("claim_amount", T.DoubleType(), True),
])
claims = spark.createDataFrame(
    [(1, "approved", 100.0), (2, " pending ", 40.0), (3, "denied", 20.0), (4, None, 30.0)],
    schema,
)

cleaned = (claims
           .withColumn("status_norm", F.lower(F.trim(F.col("status"))))
           .withColumn("claim_amount", F.coalesce(F.col("claim_amount"), F.lit(0.0)))
           .withColumn("risk_band",
                       F.when(F.col("claim_amount") >= 75, F.lit("high"))
                        .when(F.col("claim_amount") >= 25, F.lit("medium"))
                        .otherwise(F.lit("low"))))

result = cleaned.filter(F.col("status_norm") == "approved")
result.select("claim_id", "status_norm", "claim_amount", "risk_band").show(truncate=False)

# Expected: only claim 1 is returned. Edge: null status remains null after trim.
# Mistake: filtering before null/status normalization. Follow-ups: case-insensitive
# filtering, invalid status handling, and when to quarantine instead of drop.
