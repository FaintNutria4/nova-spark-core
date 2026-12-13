from abc import ABC, abstractmethod

from pyspark.sql import DataFrame


class EnrichmentRule(ABC):

    @abstractmethod
    def apply(self, df: DataFrame) -> DataFrame:
        
        raise NotImplementedError