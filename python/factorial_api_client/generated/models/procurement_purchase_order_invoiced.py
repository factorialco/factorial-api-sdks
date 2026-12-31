from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ProcurementPurchaseOrderInvoiced")


@_attrs_define
class ProcurementPurchaseOrderInvoiced:
    """Sum of the invoices linked to the order. Counts linked purchase invoices in the order's currency that have been read
    (not processing); an invoice linked to several orders counts in full on each. Before tax when amounts_before_tax is
    true: each invoice's total less its taxes. Null in create and update responses (read the order to get it) and when
    the caller may not read purchase invoices.

        Example:
            {'cents': 800000, 'currency': 'EUR'}

    """

    cents: int
    """ Amount in cents (smallest currency unit) """
    currency: str
    """ Currency code in ISO 4217 format, the order's own """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cents = self.cents

        currency = self.currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cents": cents,
                "currency": currency,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cents = d.pop("cents")

        currency = d.pop("currency")

        procurement_purchase_order_invoiced = cls(
            cents=cents,
            currency=currency,
        )

        procurement_purchase_order_invoiced.additional_properties = d
        return procurement_purchase_order_invoiced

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
