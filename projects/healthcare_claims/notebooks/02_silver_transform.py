"""Fictional Silver validation and transformation."""
from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.appName("healthcare-claims-silver").getOrCreate()
raw = spark.read.option("header", True).csv("projects/healthcare_claims/data/claims.csv")
providers = spark.read.option("header", True).csv("projects/healthcare_claims/data/providers.csv")

cleaned = (raw
           .withColumn("amount", F.col("amount").cast("decimal(12,2)")
                       .cast("decimal(12,2)"))
           .withColumn("status", F.lower(F.trim(F.col("status"))))
           .withColumn("service_date", F.to_date("service_date")))

valid = (F.col("claim_id").isNotNull()
         & F.col("provider_id").isNotNull()
         & F.col("amount").isNotNull()
         & (F.col("amount") >= 0))
accepted = cleaned.filter(valid)
rejected = cleaned.filter(~valid)
accepted.show(truncate=False)
rejected.show(truncate=False)
