from enum import Enum


class FinanceContactStatus(str, Enum):
    ACTIVE = "active"
    ARCHIVED = "archived"
    DRAFT = "draft"
    ONBOARDING = "onboarding"

    def __str__(self) -> str:
        return str(self.value)
