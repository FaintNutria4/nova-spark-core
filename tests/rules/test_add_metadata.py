from nova_spark_core import AddMetadataRule


def test_add_metadata_rule(spark):
    df = spark.createDataFrame([(1, "order-100")], ["id", "order_ref"])
    rule = AddMetadataRule(source="pos")

    result = rule.apply(df)

    assert "_source" in result.columns
    assert "_ingested_at" in result.columns
    row = result.collect()[0]
    assert row["_source"] == "pos"
