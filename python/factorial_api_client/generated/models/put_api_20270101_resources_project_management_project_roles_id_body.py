from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PutApi20270101ResourcesProjectManagementProjectRolesIdBody")


@_attrs_define
class PutApi20270101ResourcesProjectManagementProjectRolesIdBody:
    id: str
    """ The id of the project role to change. """
    role: str
    """ The new role. Can be `owner`, `editor` or `viewer`. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        role = self.role

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "role": role,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        role = d.pop("role")

        put_api_20270101_resources_project_management_project_roles_id_body = cls(
            id=id,
            role=role,
        )

        put_api_20270101_resources_project_management_project_roles_id_body.additional_properties = d
        return put_api_20270101_resources_project_management_project_roles_id_body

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
