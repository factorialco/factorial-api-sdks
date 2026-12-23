from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.post_api_20270101_resources_integrations_messaging_messages_record_inbound_body_message_type import (
    PostApi20270101ResourcesIntegrationsMessagingMessagesRecordInboundBodyMessageType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.post_api_20270101_resources_integrations_messaging_messages_record_inbound_body_media import (
        PostApi20270101ResourcesIntegrationsMessagingMessagesRecordInboundBodyMedia,
    )


T = TypeVar("T", bound="PostApi20270101ResourcesIntegrationsMessagingMessagesRecordInboundBody")


@_attrs_define
class PostApi20270101ResourcesIntegrationsMessagingMessagesRecordInboundBody:
    external_message_id: str
    """ Id the channel assigned to the message. Must not be blank. Recording the same id twice from the same app
    stores it once. """
    external_sender_id: str
    """ Id the channel uses for the contact who sent the message. Must not be blank. Messages with the same id from
    the same app belong to the same contact. """
    message_type: PostApi20270101ResourcesIntegrationsMessagingMessagesRecordInboundBodyMessageType
    """ text for a text message, flow_reply for a WhatsApp Flow submission, document for a document, other for any
    other message type (image, audio, location, etc.) """
    sent_at: str
    """ When the contact sent the message, as the channel reports it, in ISO 8601 with a UTC offset. """
    sender_phone: str | Unset = UNSET
    """ Phone number of the contact, when the channel reports it. Any formatting is accepted and normalized to
    E.164; a number that is not valid is ignored. """
    text: str | Unset = UNSET
    """ Message body. Required when message_type is text; stored as the message content. """
    response_json: str | Unset = UNSET
    """ Flow submission as the channel reports it, a JSON document sent as a string. Required when message_type is
    flow_reply; stored as the message content. Must be valid JSON. Ignored for any other message type. """
    media: PostApi20270101ResourcesIntegrationsMessagingMessagesRecordInboundBodyMedia | Unset = (
        UNSET
    )
    """ Reference to the document the contact sent. Required when message_type is document; the file itself is not
    stored. Ignored for any other message type. """
    quoted_external_message_id: str | Unset = UNSET
    """ Id the channel assigned to the message the contact quoted when replying, if any. When it is a message the
    company sent through the same app, the stored message keeps it as quoted_message_id; otherwise it is ignored.
    """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        external_message_id = self.external_message_id

        external_sender_id = self.external_sender_id

        message_type = self.message_type.value

        sent_at = self.sent_at

        sender_phone = self.sender_phone

        text = self.text

        response_json = self.response_json

        media: dict[str, Any] | Unset = UNSET
        if not isinstance(self.media, Unset):
            media = self.media.to_dict()

        quoted_external_message_id = self.quoted_external_message_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "external_message_id": external_message_id,
                "external_sender_id": external_sender_id,
                "message_type": message_type,
                "sent_at": sent_at,
            }
        )
        if sender_phone is not UNSET:
            field_dict["sender_phone"] = sender_phone
        if text is not UNSET:
            field_dict["text"] = text
        if response_json is not UNSET:
            field_dict["response_json"] = response_json
        if media is not UNSET:
            field_dict["media"] = media
        if quoted_external_message_id is not UNSET:
            field_dict["quoted_external_message_id"] = quoted_external_message_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_api_20270101_resources_integrations_messaging_messages_record_inbound_body_media import (
            PostApi20270101ResourcesIntegrationsMessagingMessagesRecordInboundBodyMedia,
        )

        d = dict(src_dict)
        external_message_id = d.pop("external_message_id")

        external_sender_id = d.pop("external_sender_id")

        message_type = (
            PostApi20270101ResourcesIntegrationsMessagingMessagesRecordInboundBodyMessageType(
                d.pop("message_type")
            )
        )

        sent_at = d.pop("sent_at")

        sender_phone = d.pop("sender_phone", UNSET)

        text = d.pop("text", UNSET)

        response_json = d.pop("response_json", UNSET)

        _media = d.pop("media", UNSET)
        media: PostApi20270101ResourcesIntegrationsMessagingMessagesRecordInboundBodyMedia | Unset
        if isinstance(_media, Unset):
            media = UNSET
        else:
            media = PostApi20270101ResourcesIntegrationsMessagingMessagesRecordInboundBodyMedia.from_dict(
                _media
            )

        quoted_external_message_id = d.pop("quoted_external_message_id", UNSET)

        post_api_20270101_resources_integrations_messaging_messages_record_inbound_body = cls(
            external_message_id=external_message_id,
            external_sender_id=external_sender_id,
            message_type=message_type,
            sent_at=sent_at,
            sender_phone=sender_phone,
            text=text,
            response_json=response_json,
            media=media,
            quoted_external_message_id=quoted_external_message_id,
        )

        post_api_20270101_resources_integrations_messaging_messages_record_inbound_body.additional_properties = d
        return post_api_20270101_resources_integrations_messaging_messages_record_inbound_body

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
