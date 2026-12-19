from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostApi20270101ResourcesProjectManagementProjectRolesBulkAssignBody")


@_attrs_define
class PostApi20270101ResourcesProjectManagementProjectRolesBulkAssignBody:
    project_ids: list[str]
    """ The ids of the projects the roles are assigned in. """
    owners: list[str] | Unset = UNSET
    """ Employee ids to assign as project owners (project admins in Factorial). """
    editors: list[str] | Unset = UNSET
    """ Employee ids to assign as project editors (project managers in Factorial). """
    viewers: list[str] | Unset = UNSET
    """ Employee ids to assign as project viewers. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        project_ids = self.project_ids

        owners: list[str] | Unset = UNSET
        if not isinstance(self.owners, Unset):
            owners = self.owners

        editors: list[str] | Unset = UNSET
        if not isinstance(self.editors, Unset):
            editors = self.editors

        viewers: list[str] | Unset = UNSET
        if not isinstance(self.viewers, Unset):
            viewers = self.viewers

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "project_ids": project_ids,
            }
        )
        if owners is not UNSET:
            field_dict["owners"] = owners
        if editors is not UNSET:
            field_dict["editors"] = editors
        if viewers is not UNSET:
            field_dict["viewers"] = viewers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        project_ids = cast(list[str], d.pop("project_ids"))

        owners = cast(list[str], d.pop("owners", UNSET))

        editors = cast(list[str], d.pop("editors", UNSET))

        viewers = cast(list[str], d.pop("viewers", UNSET))

        post_api_20270101_resources_project_management_project_roles_bulk_assign_body = cls(
            project_ids=project_ids,
            owners=owners,
            editors=editors,
            viewers=viewers,
        )

        post_api_20270101_resources_project_management_project_roles_bulk_assign_body.additional_properties = d
        return post_api_20270101_resources_project_management_project_roles_bulk_assign_body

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
