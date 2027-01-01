from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProjectManagementProjectTaskComment")


@_attrs_define
class ProjectManagementProjectTaskComment:
    id: str
    """ Identifier of the comment. """
    company_id: str
    """ Identifier of the company the comment belongs to. """
    project_task_id: str
    """ Identifier of the project task the comment is on. """
    content: str
    """ Text of the comment. It can contain HTML. """
    created_at: str
    """ When the comment was written. """
    updated_at: str
    """ When the comment was last saved. """
    author_employee_id: str | Unset = UNSET
    """ Identifier of the employee who wrote the comment. Null when it is not known. """
    author_name: str | Unset = UNSET
    """ Full name of the author. Null when it is not known. """
    edited_at: str | Unset = UNSET
    """ When the author last changed the text. Null when it was never edited. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        company_id = self.company_id

        project_task_id = self.project_task_id

        content = self.content

        created_at = self.created_at

        updated_at = self.updated_at

        author_employee_id = self.author_employee_id

        author_name = self.author_name

        edited_at = self.edited_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "company_id": company_id,
                "project_task_id": project_task_id,
                "content": content,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if author_employee_id is not UNSET:
            field_dict["author_employee_id"] = author_employee_id
        if author_name is not UNSET:
            field_dict["author_name"] = author_name
        if edited_at is not UNSET:
            field_dict["edited_at"] = edited_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        company_id = d.pop("company_id")

        project_task_id = d.pop("project_task_id")

        content = d.pop("content")

        created_at = d.pop("created_at")

        updated_at = d.pop("updated_at")

        author_employee_id = d.pop("author_employee_id", UNSET)

        author_name = d.pop("author_name", UNSET)

        edited_at = d.pop("edited_at", UNSET)

        project_management_project_task_comment = cls(
            id=id,
            company_id=company_id,
            project_task_id=project_task_id,
            content=content,
            created_at=created_at,
            updated_at=updated_at,
            author_employee_id=author_employee_id,
            author_name=author_name,
            edited_at=edited_at,
        )

        project_management_project_task_comment.additional_properties = d
        return project_management_project_task_comment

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
