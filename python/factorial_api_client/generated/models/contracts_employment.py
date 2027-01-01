from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractsEmployment")


@_attrs_define
class ContractsEmployment:
    id: str
    """ Pass this string as employment_id for a document upload if the job is eligible. """
    company_id: str
    """ The company that employs the employee. """
    employee_id: str
    """ The employee who holds the job. """
    is_main: bool
    """ True for the employee's main job. """
    name: str | Unset = UNSET
    """ The job name, or null if the job has no name. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        company_id = self.company_id

        employee_id = self.employee_id

        is_main = self.is_main

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "company_id": company_id,
                "employee_id": employee_id,
                "is_main": is_main,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        company_id = d.pop("company_id")

        employee_id = d.pop("employee_id")

        is_main = d.pop("is_main")

        name = d.pop("name", UNSET)

        contracts_employment = cls(
            id=id,
            company_id=company_id,
            employee_id=employee_id,
            is_main=is_main,
            name=name,
        )

        contracts_employment.additional_properties = d
        return contracts_employment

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
