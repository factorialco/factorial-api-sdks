from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar(
    "T", bound="PostApi20270101ResourcesEmployeeSecondaryManagersEmployeeSecondaryManagersBody"
)


@_attrs_define
class PostApi20270101ResourcesEmployeeSecondaryManagersEmployeeSecondaryManagersBody:
    employee_id: str
    """ Employee who also reports to the secondary manager. """
    secondary_manager_id: str
    """ Employee they also report to. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        employee_id = self.employee_id

        secondary_manager_id = self.secondary_manager_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "employee_id": employee_id,
                "secondary_manager_id": secondary_manager_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        employee_id = d.pop("employee_id")

        secondary_manager_id = d.pop("secondary_manager_id")

        post_api_20270101_resources_employee_secondary_managers_employee_secondary_managers_body = (
            cls(
                employee_id=employee_id,
                secondary_manager_id=secondary_manager_id,
            )
        )

        post_api_20270101_resources_employee_secondary_managers_employee_secondary_managers_body.additional_properties = d
        return (
            post_api_20270101_resources_employee_secondary_managers_employee_secondary_managers_body
        )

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
