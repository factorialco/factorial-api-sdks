from enum import Enum


class ProcurementPurchaseOrderPaymentState(str, Enum):
    NOT_PAID = "not_paid"
    PAID = "paid"
    PARTIALLY_PAID = "partially_paid"

    def __str__(self) -> str:
        return str(self.value)
