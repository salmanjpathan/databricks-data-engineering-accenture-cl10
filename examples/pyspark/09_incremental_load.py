"""Lab 09 - deterministic incremental load."""
from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.appName("lab-09-incremental").getOrCreate()
source = spark.createDataFrame(
    [(1, "2026-01-01", "A"), (2, "2026-01-03", "B"),
     (3, "2026-01-04", "C")],
    ["claim_id", "updated_at", "status"],
)
source = source.withColumn("updated_at", F.to_timestamp("updated_at"))
last_watermark = F.lit("2026-01-02").cast("timestamp")

incremental = source.filter(F.col("updated_at") > last_watermark)
incremental.show(truncate=False)

# Expected: claims 2 and 3. Production: persist the watermark only after a
# successful atomic target write. Edge: timestamp ties require a secondary column.
