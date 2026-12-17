from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.project_management_project_role_role import ProjectManagementProjectRoleRole

T = TypeVar("T", bound="ProjectManagementProjectRole")


@_attrs_define
class ProjectManagementProjectRole:
    id: str
    """ id of the project role. """
    project_id: str
    """ id of the project the role belongs to. """
    employee_id: str
    """ id of the employee holding the role. """
    role: ProjectManagementProjectRoleRole
    """ Role of the employee in the project. `owner` is shown as project admin in Factorial, `editor` as project
    manager and `viewer` as project viewer. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        project_id = self.project_id

        employee_id = self.employee_id

        role = self.role.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "project_id": project_id,
                "employee_id": employee_id,
                "role": role,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        project_id = d.pop("project_id")

        employee_id = d.pop("employee_id")

        role = ProjectManagementProjectRoleRole(d.pop("role"))

        project_management_project_role = cls(
            id=id,
            project_id=project_id,
            employee_id=employee_id,
            role=role,
        )

        project_management_project_role.additional_properties = d
        return project_management_project_role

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
