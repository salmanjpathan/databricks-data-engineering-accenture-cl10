"""Fictional Bronze ingestion for local PySpark or Databricks."""
from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.appName("healthcare-claims-bronze").getOrCreate()
claims = spark.read.option("header", True).csv("projects/healthcare_claims/data/claims.csv")

bronze = (claims
          .withColumn("_source_file", F.lit("claims.csv"))
          .withColumn("_batch_id", F.lit("batch-001"))
          .withColumn("_ingested_at", F.current_timestamp()))
bronze.show(truncate=False)
