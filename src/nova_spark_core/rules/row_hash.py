from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from nova_spark_core.rules.base import EnrichmentRule


class RowHashRule(EnrichmentRule):
    def __init__(self, columns: list[str]) -> None:
        if not columns:
            raise ValueError("columns must contain at least one column")
        self.columns = list(columns)

    def apply(self, df: DataFrame) -> DataFrame:
        missing = [c for c in self.columns if c not in df.columns]
        if missing:
            raise ValueError(f"Columns not found in DataFrame: {missing}")

        payload = F.to_json(F.struct(*[F.col(c) for c in self.columns]))
        return df.withColumn("_row_hash", F.sha2(payload, 256))
