from enum import Enum


class FinanceBudgetOptionBudgetableBy(str, Enum):
    EXPENSABLE = "expensable"
    PURCHASE_REQUEST = "purchase_request"
    TRAINING_CLASS = "training_class"

    def __str__(self) -> str:
        return str(self.value)
