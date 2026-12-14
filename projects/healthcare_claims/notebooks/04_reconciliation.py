"""Fictional source-to-Silver reconciliation."""
from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.appName("healthcare-claims-reconciliation").getOrCreate()
source = spark.read.option("header", True).csv("projects/healthcare_claims/data/claims.csv")
silver = source.withColumn("amount", F.col("amount").cast("decimal(12,2)")).filter(
    F.col("amount").isNotNull() & (F.col("amount") >= 0)
)

source_count = source.count()
accepted_count = silver.count()
rejected_count = source_count - accepted_count
print(f"source={source_count}, accepted={accepted_count}, rejected={rejected_count}")
