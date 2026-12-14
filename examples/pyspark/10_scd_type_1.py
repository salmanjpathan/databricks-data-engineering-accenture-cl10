"""Lab 10 - SCD Type 1 replacement semantics in DataFrames."""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("lab-10-scd-type-1").getOrCreate()
target = spark.createDataFrame(
    [(101, "North Clinic", "OLD"), (102, "East Clinic", "OLD")],
    ["provider_id", "provider_name", "region"],
)
source = spark.createDataFrame(
    [(101, "North Clinic", "NORTH"), (103, "West Clinic", "WEST")],
    ["provider_id", "provider_name", "region"],
)

source_ids = source.select("provider_id")
updated = (target.join(source_ids, "provider_id", "left_anti")
                 .unionByName(source))
updated.orderBy("provider_id").show(truncate=False)

# Expected: provider 101 is replaced; 102 remains; 103 is inserted.
# This DataFrame simulation demonstrates Type 1 semantics. A Databricks MERGE
# implementation provides atomic matched-update/not-matched-insert behavior.
