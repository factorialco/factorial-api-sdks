from enum import Enum


class ContractsContractVersionOrigin(str, Enum):
    EVOLUTION = "evolution"
    LEGAL_ENTITY_CHANGE = "legal_entity_change"
    PROMOTION = "promotion"

    def __str__(self) -> str:
        return str(self.value)
