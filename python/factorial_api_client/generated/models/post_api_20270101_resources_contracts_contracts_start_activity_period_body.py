from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PostApi20270101ResourcesContractsContractsStartActivityPeriodBody")


@_attrs_define
class PostApi20270101ResourcesContractsContractsStartActivityPeriodBody:
    contract_id: str
    """ The permanent seasonal contract, refers to /contracts/contracts endpoint. """
    activity_period_starts_on: str
    """ First day of the new activity period. It is not the start of the contract. """
    enable_access_now: bool
    """ Whether a terminated employee gets their access back now instead of on activity_period_starts_on. Ignored
    when the employee still has access. A termination for inactivity scheduled on or after activity_period_starts_on
    is always reversed, so the employee does not lose access during the new period. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        contract_id = self.contract_id

        activity_period_starts_on = self.activity_period_starts_on

        enable_access_now = self.enable_access_now

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "contract_id": contract_id,
                "activity_period_starts_on": activity_period_starts_on,
                "enable_access_now": enable_access_now,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        contract_id = d.pop("contract_id")

        activity_period_starts_on = d.pop("activity_period_starts_on")

        enable_access_now = d.pop("enable_access_now")

        post_api_20270101_resources_contracts_contracts_start_activity_period_body = cls(
            contract_id=contract_id,
            activity_period_starts_on=activity_period_starts_on,
            enable_access_now=enable_access_now,
        )

        post_api_20270101_resources_contracts_contracts_start_activity_period_body.additional_properties = d
        return post_api_20270101_resources_contracts_contracts_start_activity_period_body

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
