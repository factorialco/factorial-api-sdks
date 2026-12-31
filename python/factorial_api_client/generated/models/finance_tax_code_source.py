from enum import Enum


class FinanceTaxCodeSource(str, Enum):
    CUSTOM = "custom"
    INTEGRATION = "integration"
    SYSTEM = "system"

    def __str__(self) -> str:
        return str(self.value)
