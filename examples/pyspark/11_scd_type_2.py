"""Lab 11 - SCD Type 2 historical rows."""
from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.appName("lab-11-scd-type-2").getOrCreate()
target = spark.createDataFrame(
    [(101, "North Clinic", "2026-01-01", None, True),
     (102, "East Clinic", "2026-01-01", None, True)],
    ["provider_id", "provider_name", "effective_from", "effective_to", "is_current"],
)
source = spark.createDataFrame(
    [(101, "North Medical Center"), (103, "West Clinic")],
    ["provider_id", "provider_name"],
)

# Rename the source attribute before comparing it with the current target value.
source_renamed = source.withColumnRenamed("provider_name", "source_name")
changed = (target.join(source_renamed, "provider_id", "inner")
                 .filter(F.col("provider_name") != F.col("source_name"))
                 .select("provider_id", "source_name"))

current_changes = target.join(changed, "provider_id", "left_semi").filter(F.col("is_current"))
closed = current_changes.withColumn("effective_to", F.lit("2026-02-01")).withColumn("is_current", F.lit(False))
new_versions = changed.select(
    "provider_id",
    F.col("source_name").alias("provider_name"),
    F.lit("2026-02-01").alias("effective_from"),
    F.lit(None).cast("string").alias("effective_to"),
    F.lit(True).alias("is_current"),
)
unchanged = target.join(changed, "provider_id", "left_anti")
inserts = (source.join(target.select("provider_id"), "provider_id", "left_anti")
                 .select("provider_id", "provider_name",
                         F.lit("2026-02-01").alias("effective_from"),
                         F.lit(None).cast("string").alias("effective_to"),
                         F.lit(True).alias("is_current")))

result = unchanged.unionByName(closed).unionByName(new_versions).unionByName(inserts)
result.orderBy("provider_id", "effective_from").show(truncate=False)

# Databricks MERGE should update matched current rows and insert new/current rows
# in separate MERGE clauses. Edge: changes in one batch must be ordered and
# deduplicated before MERGE. Follow-ups: effective-date overlap and soft deletes.
