"""Lab 07 - nested JSON parsing."""
from pyspark.sql import SparkSession, functions as F, types as T

spark = SparkSession.builder.appName("lab-07-nested-json").getOrCreate()
schema = T.StructType([
    T.StructField("claim_id", T.IntegerType()),
    T.StructField("provider", T.StructType([
        T.StructField("provider_id", T.IntegerType()),
        T.StructField("name", T.StringType()),
    ])),
    T.StructField("diagnoses", T.ArrayType(T.StringType())),
])
rows = [(1, (101, "North Clinic"), ["I10", "E11"]),
        (2, (102, "East Clinic"), None)]
claims = spark.createDataFrame(rows, schema)

result = (claims
          .select("claim_id", "provider.provider_id", "provider.name",
                  F.explode_outer("diagnoses").alias("diagnosis_code")))
result.show(truncate=False)

# Expected: null diagnosis for claim 2 because explode_outer is used.
# Edge: malformed JSON and arrays; use from_json with schema and rescued data.
