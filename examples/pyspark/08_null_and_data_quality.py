"""Lab 08 - null handling and data-quality quarantine."""
from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.appName("lab-08-data-quality").getOrCreate()
claims = spark.createDataFrame(
    [(1, 101, 100.0), (2, None, 50.0), (3, 102, -5.0), (4, 103, None)],
    ["claim_id", "provider_id", "amount"],
)

valid = (F.col("provider_id").isNotNull() &
         F.col("amount").isNotNull() &
         (F.col("amount") >= 0))

accepted = claims.filter(valid)
rejected = claims.filter(~valid)
accepted.show(truncate=False)
rejected.select("claim_id", F.when(F.col("provider_id").isNull(), "missing_provider")
             .when(F.col("amount").isNull(), "missing_amount")
             .otherwise("negative_amount").alias("reject_reason")).show(truncate=False)

# Expected: only claim 1 is accepted. Mistake: trusting dropna to apply all columns
# without a documented business rule. Follow-ups: thresholds and quarantine table.
