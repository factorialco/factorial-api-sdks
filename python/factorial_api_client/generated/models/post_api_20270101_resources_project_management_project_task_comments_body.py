from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostApi20270101ResourcesProjectManagementProjectTaskCommentsBody")


@_attrs_define
class PostApi20270101ResourcesProjectManagementProjectTaskCommentsBody:
    project_task_id: str
    """ Identifier of the project task to comment on. """
    content: str
    """ Text of the comment. It can contain HTML and must not be blank. """
    author_employee_id: str | Unset = UNSET
    """ Employee who will be the author of the comment. Required when the request is made with an API key or a
    company token. It can be a former employee. Requests on behalf of a user ignore it and use that user. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        project_task_id = self.project_task_id

        content = self.content

        author_employee_id = self.author_employee_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "project_task_id": project_task_id,
                "content": content,
            }
        )
        if author_employee_id is not UNSET:
            field_dict["author_employee_id"] = author_employee_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        project_task_id = d.pop("project_task_id")

        content = d.pop("content")

        author_employee_id = d.pop("author_employee_id", UNSET)

        post_api_20270101_resources_project_management_project_task_comments_body = cls(
            project_task_id=project_task_id,
            content=content,
            author_employee_id=author_employee_id,
        )

        post_api_20270101_resources_project_management_project_task_comments_body.additional_properties = d
        return post_api_20270101_resources_project_management_project_task_comments_body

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
