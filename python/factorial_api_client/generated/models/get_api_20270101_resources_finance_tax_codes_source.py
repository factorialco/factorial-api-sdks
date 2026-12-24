from enum import Enum


class GetApi20270101ResourcesFinanceTaxCodesSource(str, Enum):
    CUSTOM = "custom"
    INTEGRATION = "integration"
    SYSTEM = "system"

    def __str__(self) -> str:
        return str(self.value)
