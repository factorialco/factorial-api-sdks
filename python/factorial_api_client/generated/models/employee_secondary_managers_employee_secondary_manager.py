from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EmployeeSecondaryManagersEmployeeSecondaryManager")


@_attrs_define
class EmployeeSecondaryManagersEmployeeSecondaryManager:
    id: str
    """ Secondary manager row ID """
    company_id: str
    """ Company ID """
    employee_id: str
    """ Employee who also reports to the secondary manager """
    secondary_manager_id: str
    """ Employee the employee also reports to """
    created_at: str
    """ When the secondary manager was added """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        company_id = self.company_id

        employee_id = self.employee_id

        secondary_manager_id = self.secondary_manager_id

        created_at = self.created_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "company_id": company_id,
                "employee_id": employee_id,
                "secondary_manager_id": secondary_manager_id,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        company_id = d.pop("company_id")

        employee_id = d.pop("employee_id")

        secondary_manager_id = d.pop("secondary_manager_id")

        created_at = d.pop("created_at")

        employee_secondary_managers_employee_secondary_manager = cls(
            id=id,
            company_id=company_id,
            employee_id=employee_id,
            secondary_manager_id=secondary_manager_id,
            created_at=created_at,
        )

        employee_secondary_managers_employee_secondary_manager.additional_properties = d
        return employee_secondary_managers_employee_secondary_manager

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
