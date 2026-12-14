"""Conceptual provider SCD Type 2 DataFrame lab."""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("healthcare-provider-scd2").getOrCreate()
target = spark.createDataFrame(
    [(101, "North Clinic", "2026-01-01", None, True)],
    ["provider_id", "provider_name", "effective_from", "effective_to", "is_current"],
)
source = spark.read.option("header", True).csv(
    "projects/healthcare_claims/data/providers.csv"
)

# Validate one source row per provider_id before the real Delta MERGE.
duplicates = source.groupBy("provider_id").count().filter("count > 1")
duplicates.show(truncate=False)
print("Implement the close-current + insert-new-version pattern as a Delta MERGE on Databricks.")
