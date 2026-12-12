from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostApi20270101ResourcesContractsContractsEndActivityPeriodBody")


@_attrs_define
class PostApi20270101ResourcesContractsContractsEndActivityPeriodBody:
    contract_id: str
    """ The permanent seasonal contract, refers to /contracts/contracts endpoint. """
    activity_period_ends_on: str
    """ Last day of the activity period. It is not the end of the contract. """
    employee_terminated_on: str | Unset = UNSET
    """ Day the employee is terminated for inactivity. Defaults to activity_period_ends_on and can be up to 7 days
    later. Not used when the employee stays active on another employment. """
    reassign_to_employee_id: str | Unset = UNSET
    """ Employee who takes over the people this employee manages, refers to /employees/employees endpoint. Not used
    when the employee stays active on another employment. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        contract_id = self.contract_id

        activity_period_ends_on = self.activity_period_ends_on

        employee_terminated_on = self.employee_terminated_on

        reassign_to_employee_id = self.reassign_to_employee_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "contract_id": contract_id,
                "activity_period_ends_on": activity_period_ends_on,
            }
        )
        if employee_terminated_on is not UNSET:
            field_dict["employee_terminated_on"] = employee_terminated_on
        if reassign_to_employee_id is not UNSET:
            field_dict["reassign_to_employee_id"] = reassign_to_employee_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        contract_id = d.pop("contract_id")

        activity_period_ends_on = d.pop("activity_period_ends_on")

        employee_terminated_on = d.pop("employee_terminated_on", UNSET)

        reassign_to_employee_id = d.pop("reassign_to_employee_id", UNSET)

        post_api_20270101_resources_contracts_contracts_end_activity_period_body = cls(
            contract_id=contract_id,
            activity_period_ends_on=activity_period_ends_on,
            employee_terminated_on=employee_terminated_on,
            reassign_to_employee_id=reassign_to_employee_id,
        )

        post_api_20270101_resources_contracts_contracts_end_activity_period_body.additional_properties = d
        return post_api_20270101_resources_contracts_contracts_end_activity_period_body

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
