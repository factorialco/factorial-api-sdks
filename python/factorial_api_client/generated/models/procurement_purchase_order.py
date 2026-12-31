from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.procurement_purchase_order_invoicing_state import (
    ProcurementPurchaseOrderInvoicingState,
)
from ..models.procurement_purchase_order_payment_state import ProcurementPurchaseOrderPaymentState
from ..models.procurement_purchase_order_preferred_payment_method import (
    ProcurementPurchaseOrderPreferredPaymentMethod,
)
from ..models.procurement_purchase_order_status import ProcurementPurchaseOrderStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.procurement_purchase_order_cost import ProcurementPurchaseOrderCost
    from ..models.procurement_purchase_order_header_field_values_by_key_item import (
        ProcurementPurchaseOrderHeaderFieldValuesByKeyItem,
    )
    from ..models.procurement_purchase_order_invoiced import ProcurementPurchaseOrderInvoiced
    from ..models.procurement_purchase_order_line_items_by_key_item import (
        ProcurementPurchaseOrderLineItemsByKeyItem,
    )
    from ..models.procurement_purchase_order_paid import ProcurementPurchaseOrderPaid
    from ..models.procurement_purchase_order_remaining import ProcurementPurchaseOrderRemaining
    from ..models.procurement_purchase_order_sent_to_pay import ProcurementPurchaseOrderSentToPay


T = TypeVar("T", bound="ProcurementPurchaseOrder")


@_attrs_define
class ProcurementPurchaseOrder:
    id: str
    """ Unique identifier of the purchase order """
    po_number: int
    """ Purchase order number assigned to this order """
    description: str
    """ Description or notes about the purchase order """
    status: ProcurementPurchaseOrderStatus
    """ Current status of the purchase order """
    cost: ProcurementPurchaseOrderCost
    """ Total cost of the purchase order """
    date: str
    """ Date when the purchase order was created """
    legal_entity_id: str
    """ Identifier of the legal entity that owns this purchase order """
    company_id: str
    """ Identifier of the company that owns this purchase order """
    formatted_po_number: str
    """ Formatted purchase order number with prefix (e.g., PO-00001) """
    deadline: str | Unset = UNSET
    """ Deadline date for the purchase order delivery or completion. Writable through the update endpoint (omitted
    or null keeps it); readable here so the GET -> modify -> PUT roundtrip is complete. """
    vendor_id: str | Unset = UNSET
    """ Identifier of the vendor (contact) associated with this purchase order """
    purchase_request_id: str | Unset = UNSET
    """ Identifier of the purchase request that generated this purchase order, if any. Externally-created purchase
    orders (e.g. synced from an ERP) have no purchase request. """
    preferred_payment_method: ProcurementPurchaseOrderPreferredPaymentMethod | Unset = UNSET
    """ Preferred payment method for this purchase order """
    po_template_version_id: str | Unset = UNSET
    """ Identifier of the pinned PO template version this purchase order uses. Fetch that version (and its field
    definitions) to interpret the purchase order's header and line-item field keys. Null for legacy purchase orders
    created without a template. """
    header_field_values_by_key: list[ProcurementPurchaseOrderHeaderFieldValuesByKeyItem] | Unset = (
        UNSET
    )
    """ Custom header field values, addressed by the field_key of the purchase order's PINNED template version, as
    an array of `{field_key, value}` pairs — exactly the shape the update endpoint accepts, so a GET -> modify ->
    PUT roundtrip works verbatim. Predefined fields (vendor, order_date, currency, due_date, payment_method,
    legal_entity) surface as top-level parameters instead, and computed or hidden values never appear (they are
    preserved server-side on update). Null for purchase orders without a template version. """
    line_items_by_key: list[ProcurementPurchaseOrderLineItemsByKeyItem] | Unset = UNSET
    """ Line items with their field values addressed by the field_key of the purchase order's PINNED template
    version — the same shape the update endpoint accepts: modify and send the whole set back. Rows are addressed by
    id (rows without an id are created, persisted rows missing from the set are deleted). Null for purchase orders
    without a template version. """
    invoiced: ProcurementPurchaseOrderInvoiced | Unset = UNSET
    """ Sum of the invoices linked to the order. Counts linked purchase invoices in the order's currency that have
    been read (not processing); an invoice linked to several orders counts in full on each. Before tax when
    amounts_before_tax is true: each invoice's total less its taxes. Null in create and update responses (read the
    order to get it) and when the caller may not read purchase invoices. """
    remaining: ProcurementPurchaseOrderRemaining | Unset = UNSET
    """ Order total less invoiced, never below 0: what is still to be invoiced. Before tax when amounts_before_tax
    is true, like invoiced. Null in create and update responses (read the order to get it) and when the caller may
    not read purchase invoices. """
    amounts_before_tax: bool | Unset = UNSET
    """ Whether invoiced, remaining, invoicing_state, paid, sent_to_pay and payment_state are read before tax. True
    on an order raised without tax (its line items' taxes add up to 0, or it has no priced line items): the supplier
    adds the VAT on the invoice, so each invoice counts as its total less its taxes. False when the order states a
    tax, a negative one (a withholding) included, and the figures are totals with tax. Null in create and update
    responses (read the order to get it) and when the caller may not read purchase invoices. """
    invoicing_state: ProcurementPurchaseOrderInvoicingState | Unset = UNSET
    """ How much of the order total the invoices cover: not_invoiced, partially_invoiced, invoiced or over_the_order
    (invoiced past the total, shown and not blocked). The invoices count before tax when amounts_before_tax is true.
    Not the order status, which does not change with it. An invoice shared with another order counts in full on
    each, so both orders can read over_the_order without a real overrun. Null in create and update responses (read
    the order to get it) and when the caller may not read purchase invoices. """
    paid: ProcurementPurchaseOrderPaid | Unset = UNSET
    """ Sum of the counted invoices with status paid. An invoice sent to pay does not count; reverting a payment
    lowers it. Before tax when amounts_before_tax is true: each invoice's total less its taxes. Null in create and
    update responses (read the order to get it) and when the caller may not read purchase invoices. """
    sent_to_pay: ProcurementPurchaseOrderSentToPay | Unset = UNSET
    """ Sum of the counted invoices with status sent_to_pay: the payment is on its way. Before tax when
    amounts_before_tax is true: each invoice's total less its taxes. Null in create and update responses (read the
    order to get it) and when the caller may not read purchase invoices. """
    payment_state: ProcurementPurchaseOrderPaymentState | Unset = UNSET
    """ How much of what was invoiced is paid: not_paid, partially_paid or paid. Null in create and update responses
    (read the order to get it) and when the caller may not read purchase invoices. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        po_number = self.po_number

        description = self.description

        status = self.status.value

        cost = self.cost.to_dict()

        date = self.date

        legal_entity_id = self.legal_entity_id

        company_id = self.company_id

        formatted_po_number = self.formatted_po_number

        deadline = self.deadline

        vendor_id = self.vendor_id

        purchase_request_id = self.purchase_request_id

        preferred_payment_method: str | Unset = UNSET
        if not isinstance(self.preferred_payment_method, Unset):
            preferred_payment_method = self.preferred_payment_method.value if self.preferred_payment_method is not None else None

        po_template_version_id = self.po_template_version_id

        header_field_values_by_key: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.header_field_values_by_key, Unset):
            header_field_values_by_key = []
            for header_field_values_by_key_item_data in self.header_field_values_by_key:
                header_field_values_by_key_item = header_field_values_by_key_item_data.to_dict()
                header_field_values_by_key.append(header_field_values_by_key_item)

        line_items_by_key: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.line_items_by_key, Unset):
            line_items_by_key = []
            for line_items_by_key_item_data in self.line_items_by_key:
                line_items_by_key_item = line_items_by_key_item_data.to_dict()
                line_items_by_key.append(line_items_by_key_item)

        invoiced: dict[str, Any] | Unset = UNSET
        if not isinstance(self.invoiced, Unset):
            invoiced = self.invoiced.to_dict()

        remaining: dict[str, Any] | Unset = UNSET
        if not isinstance(self.remaining, Unset):
            remaining = self.remaining.to_dict()

        amounts_before_tax = self.amounts_before_tax

        invoicing_state: str | Unset = UNSET
        if not isinstance(self.invoicing_state, Unset):
            invoicing_state = self.invoicing_state.value if self.invoicing_state is not None else None

        paid: dict[str, Any] | Unset = UNSET
        if not isinstance(self.paid, Unset):
            paid = self.paid.to_dict()

        sent_to_pay: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sent_to_pay, Unset):
            sent_to_pay = self.sent_to_pay.to_dict()

        payment_state: str | Unset = UNSET
        if not isinstance(self.payment_state, Unset):
            payment_state = self.payment_state.value if self.payment_state is not None else None

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "po_number": po_number,
                "description": description,
                "status": status,
                "cost": cost,
                "date": date,
                "legal_entity_id": legal_entity_id,
                "company_id": company_id,
                "formatted_po_number": formatted_po_number,
            }
        )
        if deadline is not UNSET:
            field_dict["deadline"] = deadline
        if vendor_id is not UNSET:
            field_dict["vendor_id"] = vendor_id
        if purchase_request_id is not UNSET:
            field_dict["purchase_request_id"] = purchase_request_id
        if preferred_payment_method is not UNSET:
            field_dict["preferred_payment_method"] = preferred_payment_method
        if po_template_version_id is not UNSET:
            field_dict["po_template_version_id"] = po_template_version_id
        if header_field_values_by_key is not UNSET:
            field_dict["header_field_values_by_key"] = header_field_values_by_key
        if line_items_by_key is not UNSET:
            field_dict["line_items_by_key"] = line_items_by_key
        if invoiced is not UNSET:
            field_dict["invoiced"] = invoiced
        if remaining is not UNSET:
            field_dict["remaining"] = remaining
        if amounts_before_tax is not UNSET:
            field_dict["amounts_before_tax"] = amounts_before_tax
        if invoicing_state is not UNSET:
            field_dict["invoicing_state"] = invoicing_state
        if paid is not UNSET:
            field_dict["paid"] = paid
        if sent_to_pay is not UNSET:
            field_dict["sent_to_pay"] = sent_to_pay
        if payment_state is not UNSET:
            field_dict["payment_state"] = payment_state

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.procurement_purchase_order_cost import ProcurementPurchaseOrderCost
        from ..models.procurement_purchase_order_header_field_values_by_key_item import (
            ProcurementPurchaseOrderHeaderFieldValuesByKeyItem,
        )
        from ..models.procurement_purchase_order_invoiced import ProcurementPurchaseOrderInvoiced
        from ..models.procurement_purchase_order_line_items_by_key_item import (
            ProcurementPurchaseOrderLineItemsByKeyItem,
        )
        from ..models.procurement_purchase_order_paid import ProcurementPurchaseOrderPaid
        from ..models.procurement_purchase_order_remaining import ProcurementPurchaseOrderRemaining
        from ..models.procurement_purchase_order_sent_to_pay import (
            ProcurementPurchaseOrderSentToPay,
        )

        d = dict(src_dict)
        id = d.pop("id")

        po_number = d.pop("po_number")

        description = d.pop("description")

        status = ProcurementPurchaseOrderStatus(d.pop("status"))

        cost = ProcurementPurchaseOrderCost.from_dict(d.pop("cost"))

        date = d.pop("date")

        legal_entity_id = d.pop("legal_entity_id")

        company_id = d.pop("company_id")

        formatted_po_number = d.pop("formatted_po_number")

        deadline = d.pop("deadline", UNSET)

        vendor_id = d.pop("vendor_id", UNSET)

        purchase_request_id = d.pop("purchase_request_id", UNSET)

        _preferred_payment_method = d.pop("preferred_payment_method", UNSET)
        preferred_payment_method: ProcurementPurchaseOrderPreferredPaymentMethod | Unset
        if isinstance(_preferred_payment_method, Unset):
            preferred_payment_method = UNSET
        else:
            preferred_payment_method = ProcurementPurchaseOrderPreferredPaymentMethod(
                _preferred_payment_method
            ) if _preferred_payment_method is not None else None

        po_template_version_id = d.pop("po_template_version_id", UNSET)

        _header_field_values_by_key = d.pop("header_field_values_by_key", UNSET)
        header_field_values_by_key: (
            list[ProcurementPurchaseOrderHeaderFieldValuesByKeyItem] | Unset
        ) = UNSET
        if _header_field_values_by_key is not UNSET:
            header_field_values_by_key = []
            for header_field_values_by_key_item_data in _header_field_values_by_key:
                header_field_values_by_key_item = (
                    ProcurementPurchaseOrderHeaderFieldValuesByKeyItem.from_dict(
                        header_field_values_by_key_item_data
                    )
                )

                header_field_values_by_key.append(header_field_values_by_key_item)

        _line_items_by_key = d.pop("line_items_by_key", UNSET)
        line_items_by_key: list[ProcurementPurchaseOrderLineItemsByKeyItem] | Unset = UNSET
        if _line_items_by_key is not UNSET:
            line_items_by_key = []
            for line_items_by_key_item_data in _line_items_by_key:
                line_items_by_key_item = ProcurementPurchaseOrderLineItemsByKeyItem.from_dict(
                    line_items_by_key_item_data
                )

                line_items_by_key.append(line_items_by_key_item)

        _invoiced = d.pop("invoiced", UNSET)
        invoiced: ProcurementPurchaseOrderInvoiced | Unset
        if isinstance(_invoiced, Unset):
            invoiced = UNSET
        else:
            invoiced = ProcurementPurchaseOrderInvoiced.from_dict(_invoiced)

        _remaining = d.pop("remaining", UNSET)
        remaining: ProcurementPurchaseOrderRemaining | Unset
        if isinstance(_remaining, Unset):
            remaining = UNSET
        else:
            remaining = ProcurementPurchaseOrderRemaining.from_dict(_remaining)

        amounts_before_tax = d.pop("amounts_before_tax", UNSET)

        _invoicing_state = d.pop("invoicing_state", UNSET)
        invoicing_state: ProcurementPurchaseOrderInvoicingState | Unset
        if isinstance(_invoicing_state, Unset):
            invoicing_state = UNSET
        else:
            invoicing_state = ProcurementPurchaseOrderInvoicingState(_invoicing_state) if _invoicing_state is not None else None

        _paid = d.pop("paid", UNSET)
        paid: ProcurementPurchaseOrderPaid | Unset
        if isinstance(_paid, Unset):
            paid = UNSET
        else:
            paid = ProcurementPurchaseOrderPaid.from_dict(_paid)

        _sent_to_pay = d.pop("sent_to_pay", UNSET)
        sent_to_pay: ProcurementPurchaseOrderSentToPay | Unset
        if isinstance(_sent_to_pay, Unset):
            sent_to_pay = UNSET
        else:
            sent_to_pay = ProcurementPurchaseOrderSentToPay.from_dict(_sent_to_pay)

        _payment_state = d.pop("payment_state", UNSET)
        payment_state: ProcurementPurchaseOrderPaymentState | Unset
        if isinstance(_payment_state, Unset):
            payment_state = UNSET
        else:
            payment_state = ProcurementPurchaseOrderPaymentState(_payment_state) if _payment_state is not None else None

        procurement_purchase_order = cls(
            id=id,
            po_number=po_number,
            description=description,
            status=status,
            cost=cost,
            date=date,
            legal_entity_id=legal_entity_id,
            company_id=company_id,
            formatted_po_number=formatted_po_number,
            deadline=deadline,
            vendor_id=vendor_id,
            purchase_request_id=purchase_request_id,
            preferred_payment_method=preferred_payment_method,
            po_template_version_id=po_template_version_id,
            header_field_values_by_key=header_field_values_by_key,
            line_items_by_key=line_items_by_key,
            invoiced=invoiced,
            remaining=remaining,
            amounts_before_tax=amounts_before_tax,
            invoicing_state=invoicing_state,
            paid=paid,
            sent_to_pay=sent_to_pay,
            payment_state=payment_state,
        )

        procurement_purchase_order.additional_properties = d
        return procurement_purchase_order

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
