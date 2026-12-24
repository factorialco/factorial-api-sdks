from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.put_api_20270101_resources_compensations_employees_compensations_id_body_strategy_type import (
    PutApi20270101ResourcesCompensationsEmployeesCompensationsIdBodyStrategyType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PutApi20270101ResourcesCompensationsEmployeesCompensationsIdBody")


@_attrs_define
class PutApi20270101ResourcesCompensationsEmployeesCompensationsIdBody:
    id: str
    """ Employee compensation id """
    is_overwritten: bool
    """ When true, the provided `amount_scaled` becomes the manual override """
    amount_scaled: int | Unset = UNSET
    """ Amount in hundredths for unit and distance concepts (2.5 km is 250), cents for money and minutes for time.
    Values with decimals return 422 when the company cannot store decimals yet. Older API versions only take whole
    numbers, so sending back the whole number they read keeps the decimals already stored when the company can store
    decimals. Send the exact value here, for example 200 to change 2.5 km to 2 km. """
    amount_overwritten_scaled: int | Unset = UNSET
    """ Manual override of the strategy-computed amount, in hundredths for unit and distance concepts (2.5 km is
    250), cents for money and minutes for time. Values with decimals return 422 when the company cannot store
    decimals yet; not allowed on fixed-strategy records (422 `overwrite_not_applicable`). Older API versions only
    take whole numbers, so sending back the whole number they read keeps the decimals already stored when the
    company can store decimals. Send the exact value here, for example 200 to change 2.5 km to 2 km. """
    strategy_type: (
        PutApi20270101ResourcesCompensationsEmployeesCompensationsIdBodyStrategyType | Unset
    ) = UNSET
    """ Amount strategy discriminator """
    unit_symbol: str | Unset = UNSET
    """ Unit symbol (e.g. `EUR`) """
    upper_limit_scaled: int | Unset = UNSET
    """ Upper limit for variable-strategy compensations, in hundredths for unit and distance concepts (2.5 km is
    250), cents for money and minutes for time. Values with decimals return 422 when the company cannot store
    decimals yet (nullable; ignored on fixed / per_worked_day strategies). Older API versions only take whole
    numbers, so sending back the whole number they read keeps the decimals already stored when the company can store
    decimals. Send the exact value here, for example 200 to change 2.5 km to 2 km. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        is_overwritten = self.is_overwritten

        amount_scaled = self.amount_scaled

        amount_overwritten_scaled = self.amount_overwritten_scaled

        strategy_type: str | Unset = UNSET
        if not isinstance(self.strategy_type, Unset):
            strategy_type = self.strategy_type.value if self.strategy_type is not None else None

        unit_symbol = self.unit_symbol

        upper_limit_scaled = self.upper_limit_scaled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "is_overwritten": is_overwritten,
            }
        )
        if amount_scaled is not UNSET:
            field_dict["amount_scaled"] = amount_scaled
        if amount_overwritten_scaled is not UNSET:
            field_dict["amount_overwritten_scaled"] = amount_overwritten_scaled
        if strategy_type is not UNSET:
            field_dict["strategy_type"] = strategy_type
        if unit_symbol is not UNSET:
            field_dict["unit_symbol"] = unit_symbol
        if upper_limit_scaled is not UNSET:
            field_dict["upper_limit_scaled"] = upper_limit_scaled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        is_overwritten = d.pop("is_overwritten")

        amount_scaled = d.pop("amount_scaled", UNSET)

        amount_overwritten_scaled = d.pop("amount_overwritten_scaled", UNSET)

        _strategy_type = d.pop("strategy_type", UNSET)
        strategy_type: (
            PutApi20270101ResourcesCompensationsEmployeesCompensationsIdBodyStrategyType | Unset
        )
        if isinstance(_strategy_type, Unset):
            strategy_type = UNSET
        else:
            strategy_type = (
                PutApi20270101ResourcesCompensationsEmployeesCompensationsIdBodyStrategyType(
                    _strategy_type
                ) if _strategy_type is not None else None
            )

        unit_symbol = d.pop("unit_symbol", UNSET)

        upper_limit_scaled = d.pop("upper_limit_scaled", UNSET)

        put_api_20270101_resources_compensations_employees_compensations_id_body = cls(
            id=id,
            is_overwritten=is_overwritten,
            amount_scaled=amount_scaled,
            amount_overwritten_scaled=amount_overwritten_scaled,
            strategy_type=strategy_type,
            unit_symbol=unit_symbol,
            upper_limit_scaled=upper_limit_scaled,
        )

        put_api_20270101_resources_compensations_employees_compensations_id_body.additional_properties = d
        return put_api_20270101_resources_compensations_employees_compensations_id_body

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
