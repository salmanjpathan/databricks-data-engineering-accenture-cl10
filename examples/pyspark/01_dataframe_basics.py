"""Lab 01 - DataFrame basics."""
# Problem: load claims data with an explicit schema and return a customer summary.
# Expected: total_claim_amount and claim_count are grouped by customer_id.
from pyspark.sql import SparkSession, functions as F, types as T

spark = (SparkSession.builder.appName("lab-01-dataframe-basics").getOrCreate())
schema = T.StructType([
    T.StructField("customer_id", T.IntegerType(), False),
    T.StructField("claim_amount", T.DoubleType(), True),
])
data = [(101, 250.50), (101, 149.50), (102, None), (103, 500.0)]

claims = spark.createDataFrame(data, schema)
result = (claims
          .fillna({"claim_amount": 0.0})
          .groupBy("customer_id")
          .agg(F.count("*").alias("claim_count"),
               F.round(F.sum("claim_amount"), 2).alias("total_claim_amount"))
          .orderBy("customer_id"))
result.show(truncate=False)

# Solution: explicit schemas prevent accidental type inference; fillna replaces null
# only for the named column. Edge: collect is avoided. Follow-ups: why explicit
# schemas matter? How would you handle invalid numeric strings before the cast?
