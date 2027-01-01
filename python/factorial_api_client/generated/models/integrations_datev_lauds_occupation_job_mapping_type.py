from enum import Enum


class IntegrationsDatevLaudsOccupationJobMappingType(str, Enum):
    MANUAL = "manual"
    SUGGESTED = "suggested"

    def __str__(self) -> str:
        return str(self.value)
