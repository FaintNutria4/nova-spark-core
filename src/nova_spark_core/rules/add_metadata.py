from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from nova_spark_core.rules.base import EnrichmentRule


class AddMetadataRule(EnrichmentRule):

    def __init__(self, source: str) -> None:
        self.source = source

    def apply(self, df: DataFrame) -> DataFrame:
        return (
            df.withColumn("_source", F.lit(self.source))
            .withColumn("_ingested_at", F.current_timestamp())
        )