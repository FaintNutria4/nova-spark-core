import pytest

from nova_spark_core import RowHashRule


def test_row_hash_deterministic_and_sensitive(spark):
    df = spark.createDataFrame([(1, "a", "x"), (1, "a", "y")], ["id", "name", "extra"])
    rule = RowHashRule(["id", "name"])

    rows = rule.apply(df).collect()

    assert "_row_hash" in rows[0]
    assert rows[0]["_row_hash"] == rows[1]["_row_hash"]


def test_row_hash_changes_with_selected_columns(spark):
    df = spark.createDataFrame([(1, "a"), (1, "b")], ["id", "name"])
    rows = RowHashRule(["id", "name"]).apply(df).collect()
    assert rows[0]["_row_hash"] != rows[1]["_row_hash"]


def test_row_hash_rejects_invalid_columns(spark):
    df = spark.createDataFrame([(1,)], ["id"])
    with pytest.raises(ValueError):
        RowHashRule([])
    with pytest.raises(ValueError):
        RowHashRule(["missing"]).apply(df)
