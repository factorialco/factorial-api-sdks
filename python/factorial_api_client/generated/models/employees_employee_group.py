from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EmployeesEmployeeGroup")


@_attrs_define
class EmployeesEmployeeGroup:
    id: str
    """ Employee group identifier. """
    legal_entity_id: str
    """ The legal entity the group belongs to. """
    main: bool
    """ Whether it is the legal entity's main group, the one new employees join by default. """
    name: str
    """ The group's name. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        legal_entity_id = self.legal_entity_id

        main = self.main

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "legal_entity_id": legal_entity_id,
                "main": main,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        legal_entity_id = d.pop("legal_entity_id")

        main = d.pop("main")

        name = d.pop("name")

        employees_employee_group = cls(
            id=id,
            legal_entity_id=legal_entity_id,
            main=main,
            name=name,
        )

        employees_employee_group.additional_properties = d
        return employees_employee_group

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
