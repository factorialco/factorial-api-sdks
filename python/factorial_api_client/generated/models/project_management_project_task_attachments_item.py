from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProjectManagementProjectTaskAttachmentsItem")


@_attrs_define
class ProjectManagementProjectTaskAttachmentsItem:
    id: str
    """ The ID of the file, the one an update takes in `files_to_remove`. """
    filename: str
    """ The name of the file. """
    url: str
    """ A signed url to download the file, which expires after 65 minutes. """
    created_at: str
    """ When the file was attached. """
    content_type: str | Unset = UNSET
    """ The media type of the file. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        filename = self.filename

        url = self.url

        created_at = self.created_at

        content_type = self.content_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "filename": filename,
                "url": url,
                "created_at": created_at,
            }
        )
        if content_type is not UNSET:
            field_dict["content_type"] = content_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        filename = d.pop("filename")

        url = d.pop("url")

        created_at = d.pop("created_at")

        content_type = d.pop("content_type", UNSET)

        project_management_project_task_attachments_item = cls(
            id=id,
            filename=filename,
            url=url,
            created_at=created_at,
            content_type=content_type,
        )

        project_management_project_task_attachments_item.additional_properties = d
        return project_management_project_task_attachments_item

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
