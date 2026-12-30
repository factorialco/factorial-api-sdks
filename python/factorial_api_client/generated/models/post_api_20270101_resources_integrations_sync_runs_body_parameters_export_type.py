from enum import Enum


class PostApi20270101ResourcesIntegrationsSyncRunsBodyParametersExportType(str, Enum):
    LEAVES = "leaves"
    TIME = "time"

    def __str__(self) -> str:
        return str(self.value)
