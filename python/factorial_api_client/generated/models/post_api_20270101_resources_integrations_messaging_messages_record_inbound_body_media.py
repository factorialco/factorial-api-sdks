from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar(
    "T", bound="PostApi20270101ResourcesIntegrationsMessagingMessagesRecordInboundBodyMedia"
)


@_attrs_define
class PostApi20270101ResourcesIntegrationsMessagingMessagesRecordInboundBodyMedia:
    """Reference to the document the contact sent. Required when message_type is document; the file itself is not stored.
    Ignored for any other message type.

    """

    external_id: str | Unset = UNSET
    """ Id the channel assigned to the file. Required and must not be blank when message_type is document. """
    mime_type: str | Unset = UNSET
    """ MIME type of the file, when the channel reports it """
    filename: str | Unset = UNSET
    """ Name of the file, when the channel reports it; stored as the message content. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        external_id = self.external_id

        mime_type = self.mime_type

        filename = self.filename

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if external_id is not UNSET:
            field_dict["external_id"] = external_id
        if mime_type is not UNSET:
            field_dict["mime_type"] = mime_type
        if filename is not UNSET:
            field_dict["filename"] = filename

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        external_id = d.pop("external_id", UNSET)

        mime_type = d.pop("mime_type", UNSET)

        filename = d.pop("filename", UNSET)

        post_api_20270101_resources_integrations_messaging_messages_record_inbound_body_media = cls(
            external_id=external_id,
            mime_type=mime_type,
            filename=filename,
        )

        post_api_20270101_resources_integrations_messaging_messages_record_inbound_body_media.additional_properties = d
        return post_api_20270101_resources_integrations_messaging_messages_record_inbound_body_media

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
