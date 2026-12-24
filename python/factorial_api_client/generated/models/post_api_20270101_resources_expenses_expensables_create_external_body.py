from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.post_api_20270101_resources_expenses_expensables_create_external_body_payment import (
    PostApi20270101ResourcesExpensesExpensablesCreateExternalBodyPayment,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostApi20270101ResourcesExpensesExpensablesCreateExternalBody")


@_attrs_define
class PostApi20270101ResourcesExpensesExpensablesCreateExternalBody:
    company_id: str
    """ The ID of the company """
    employee_id: str
    """ The ID of the employee who owns the expense """
    external_reference: str
    """ Your own identifier for the expense, unique within the company, up to 255 characters and not blank. A second
    create with the same value fails with a 409 conflict naming the existing expense id, so retries are safe. It is
    shown as the expense reference. """
    amount: int
    """ The total amount in cents. Negative for refunds; zero is refused. """
    currency: str
    """ The currency of the amount, as an uppercase ISO 4217 code. Required, there is no default. """
    effective_on: str
    """ When the spend was charged, not when the trip or service takes place. At most one day in the future. """
    description: str | Unset = UNSET
    """ A free-text description of the expense """
    merchant_name: str | Unset = UNSET
    """ The name of the merchant, up to 255 characters """
    merchant_tin: str | Unset = UNSET
    """ The tax identification number of the merchant, up to 255 characters """
    category_id: str | Unset = UNSET
    """ The ID of the expense category """
    payment: PostApi20270101ResourcesExpensesExpensablesCreateExternalBodyPayment | Unset = UNSET
    """ Who paid, `reimbursable` (the employee, who is owed it back) or `not_reimbursable` (the company). Defaults
    to `reimbursable`. """
    payment_method: str | Unset = UNSET
    """ How it was paid, as the id of a visible option in the company's payment-method list for the given `payment`,
    such as `corporate_credit_card`. Refused when the company has the field turned off, and `factorial_card` is
    always refused. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        company_id = self.company_id

        employee_id = self.employee_id

        external_reference = self.external_reference

        amount = self.amount

        currency = self.currency

        effective_on = self.effective_on

        description = self.description

        merchant_name = self.merchant_name

        merchant_tin = self.merchant_tin

        category_id = self.category_id

        payment: str | Unset = UNSET
        if not isinstance(self.payment, Unset):
            payment = self.payment.value if self.payment is not None else None

        payment_method = self.payment_method

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "company_id": company_id,
                "employee_id": employee_id,
                "external_reference": external_reference,
                "amount": amount,
                "currency": currency,
                "effective_on": effective_on,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if merchant_name is not UNSET:
            field_dict["merchant_name"] = merchant_name
        if merchant_tin is not UNSET:
            field_dict["merchant_tin"] = merchant_tin
        if category_id is not UNSET:
            field_dict["category_id"] = category_id
        if payment is not UNSET:
            field_dict["payment"] = payment
        if payment_method is not UNSET:
            field_dict["payment_method"] = payment_method

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        company_id = d.pop("company_id")

        employee_id = d.pop("employee_id")

        external_reference = d.pop("external_reference")

        amount = d.pop("amount")

        currency = d.pop("currency")

        effective_on = d.pop("effective_on")

        description = d.pop("description", UNSET)

        merchant_name = d.pop("merchant_name", UNSET)

        merchant_tin = d.pop("merchant_tin", UNSET)

        category_id = d.pop("category_id", UNSET)

        _payment = d.pop("payment", UNSET)
        payment: PostApi20270101ResourcesExpensesExpensablesCreateExternalBodyPayment | Unset
        if isinstance(_payment, Unset):
            payment = UNSET
        else:
            payment = PostApi20270101ResourcesExpensesExpensablesCreateExternalBodyPayment(_payment) if _payment is not None else None

        payment_method = d.pop("payment_method", UNSET)

        post_api_20270101_resources_expenses_expensables_create_external_body = cls(
            company_id=company_id,
            employee_id=employee_id,
            external_reference=external_reference,
            amount=amount,
            currency=currency,
            effective_on=effective_on,
            description=description,
            merchant_name=merchant_name,
            merchant_tin=merchant_tin,
            category_id=category_id,
            payment=payment,
            payment_method=payment_method,
        )

        post_api_20270101_resources_expenses_expensables_create_external_body.additional_properties = d
        return post_api_20270101_resources_expenses_expensables_create_external_body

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
