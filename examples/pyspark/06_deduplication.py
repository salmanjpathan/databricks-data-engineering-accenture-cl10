"""Lab 06 - deterministic deduplication."""
from pyspark.sql import SparkSession, functions as F, Window

spark = SparkSession.builder.appName("lab-06-deduplication").getOrCreate()
claims = spark.createDataFrame(
    [(1, "C001", "2026-01-01", "approved"),
     (1, "C001", "2026-01-02", "approved"),
     (2, "C002", "2026-01-03", "denied")],
    ["claim_id", "customer_id", "update_date", "status"],
)

w = Window.partitionBy("claim_id").orderBy(F.col("update_date").desc())
deduplicated = (claims.withColumn("_rn", F.row_number().over(w))
                      .filter(F.col("_rn") == 1)
                      .drop("_rn"))
deduplicated.show(truncate=False)

# Expected: claim 1 keeps 2026-01-02 and claim 2 remains. Mistake: dropDuplicates
# can lose the requested newest version unless partition and ordering are explicit.
