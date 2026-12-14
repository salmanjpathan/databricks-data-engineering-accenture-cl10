"""Lab 03 - joins and duplicate-key safeguards."""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("lab-03-joins").getOrCreate()
claims = spark.createDataFrame(
    [(1, 101, 100.0), (2, 101, 50.0), (3, 102, 75.0)],
    ["claim_id", "provider_id", "amount"],
)
providers = spark.createDataFrame(
    [(101, "North Clinic"), (102, "East Clinic")],
    ["provider_id", "provider_name"],
)

enriched = claims.join(providers, "provider_id", "left")
enriched.show(truncate=False)

# Expected: every claim is returned with one provider name. Before joining,
# profile provider key uniqueness and claim key cardinality. Mistake: joining
# on a non-unique dimension key multiplies claims. Follow-ups: left semi/anti joins.
