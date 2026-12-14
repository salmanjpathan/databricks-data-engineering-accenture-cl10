"""Local unit tests with pyspark, executed by pytest."""
import pytest

pyspark = pytest.importorskip("pyspark")
from pyspark.sql import SparkSession


@pytest.fixture(scope="module")
def spark():
    session = SparkSession.builder.master("local[1]").appName("healthcare-tests").getOrCreate()
    yield session
    session.stop()


def test_negative_amount_can_be_separated(spark):
    df = spark.createDataFrame([(1, -10.0), (2, 20.0)], ["claim_id", "amount"])
    valid = df.filter(df.amount >= 0)
    invalid = df.filter(df.amount < 0)
    assert valid.count() == 1
    assert invalid.count() == 1


def test_duplicate_provider_key_detection(spark):
    df = spark.createDataFrame(
        [("P1", "North"), ("P1", "North"), ("P2", "East")],
        ["provider_id", "provider_name"],
    )
    duplicate_count = df.groupBy("provider_id").count().filter("count > 1").count()
    assert duplicate_count == 1
