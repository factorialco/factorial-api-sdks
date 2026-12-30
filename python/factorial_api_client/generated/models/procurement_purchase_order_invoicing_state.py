from enum import Enum


class ProcurementPurchaseOrderInvoicingState(str, Enum):
    INVOICED = "invoiced"
    NOT_INVOICED = "not_invoiced"
    OVER_THE_ORDER = "over_the_order"
    PARTIALLY_INVOICED = "partially_invoiced"

    def __str__(self) -> str:
        return str(self.value)
