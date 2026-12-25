from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.integrations_messaging_message_direction import IntegrationsMessagingMessageDirection
from ..models.integrations_messaging_message_failure_reason import (
    IntegrationsMessagingMessageFailureReason,
)
from ..models.integrations_messaging_message_message_type import (
    IntegrationsMessagingMessageMessageType,
)
from ..models.integrations_messaging_message_status import IntegrationsMessagingMessageStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="IntegrationsMessagingMessage")


@_attrs_define
class IntegrationsMessagingMessage:
    id: str
    """ Identifier of the message """
    company_id: str
    """ Identifier of the company """
    contact_id: str
    """ Identifier of the contact """
    external_message_id: str
    """ Id the channel assigned to the message """
    direction: IntegrationsMessagingMessageDirection
    """ Whether the contact sent the message (inbound) or the company did (outbound) """
    sent_at: str
    """ When the message was sent, in ISO 8601 """
    created_at: str
    """ When the message was stored """
    updated_at: str
    """ When the message was last updated """
    message_type: IntegrationsMessagingMessageMessageType | Unset = UNSET
    """ Kind of the message: text, flow_reply, document or other; null for outbound messages and for messages stored
    before types were recorded """
    content: str | Unset = UNSET
    """ Text of a text message, the JSON response of a flow reply, or the filename of a document; null for any other
    message """
    status: IntegrationsMessagingMessageStatus | Unset = UNSET
    """ Delivery status of a message the company sent (pending, sent, delivered, read or failed); null for an
    inbound message """
    failure_reason: IntegrationsMessagingMessageFailureReason | Unset = UNSET
    """ Why a failed message failed; null for any other message. unconfirmed is never returned. """
    media_external_id: str | Unset = UNSET
    """ Id the channel assigned to the file of a document; null for any other message """
    media_mime_type: str | Unset = UNSET
    """ MIME type of the file of a document, when the channel reported it """
    quoted_message_id: str | Unset = UNSET
    """ Identifier of the message the company sent that the contact quoted in this reply; null when the reply quotes
    none """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        company_id = self.company_id

        contact_id = self.contact_id

        external_message_id = self.external_message_id

        direction = self.direction.value

        sent_at = self.sent_at

        created_at = self.created_at

        updated_at = self.updated_at

        message_type: str | Unset = UNSET
        if not isinstance(self.message_type, Unset):
            message_type = self.message_type.value if self.message_type is not None else None

        content = self.content

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value if self.status is not None else None

        failure_reason: str | Unset = UNSET
        if not isinstance(self.failure_reason, Unset):
            failure_reason = self.failure_reason.value if self.failure_reason is not None else None

        media_external_id = self.media_external_id

        media_mime_type = self.media_mime_type

        quoted_message_id = self.quoted_message_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "company_id": company_id,
                "contact_id": contact_id,
                "external_message_id": external_message_id,
                "direction": direction,
                "sent_at": sent_at,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if message_type is not UNSET:
            field_dict["message_type"] = message_type
        if content is not UNSET:
            field_dict["content"] = content
        if status is not UNSET:
            field_dict["status"] = status
        if failure_reason is not UNSET:
            field_dict["failure_reason"] = failure_reason
        if media_external_id is not UNSET:
            field_dict["media_external_id"] = media_external_id
        if media_mime_type is not UNSET:
            field_dict["media_mime_type"] = media_mime_type
        if quoted_message_id is not UNSET:
            field_dict["quoted_message_id"] = quoted_message_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        company_id = d.pop("company_id")

        contact_id = d.pop("contact_id")

        external_message_id = d.pop("external_message_id")

        direction = IntegrationsMessagingMessageDirection(d.pop("direction"))

        sent_at = d.pop("sent_at")

        created_at = d.pop("created_at")

        updated_at = d.pop("updated_at")

        _message_type = d.pop("message_type", UNSET)
        message_type: IntegrationsMessagingMessageMessageType | Unset
        if isinstance(_message_type, Unset):
            message_type = UNSET
        else:
            message_type = IntegrationsMessagingMessageMessageType(_message_type) if _message_type is not None else None

        content = d.pop("content", UNSET)

        _status = d.pop("status", UNSET)
        status: IntegrationsMessagingMessageStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = IntegrationsMessagingMessageStatus(_status) if _status is not None else None

        _failure_reason = d.pop("failure_reason", UNSET)
        failure_reason: IntegrationsMessagingMessageFailureReason | Unset
        if isinstance(_failure_reason, Unset):
            failure_reason = UNSET
        else:
            failure_reason = IntegrationsMessagingMessageFailureReason(_failure_reason) if _failure_reason is not None else None

        media_external_id = d.pop("media_external_id", UNSET)

        media_mime_type = d.pop("media_mime_type", UNSET)

        quoted_message_id = d.pop("quoted_message_id", UNSET)

        integrations_messaging_message = cls(
            id=id,
            company_id=company_id,
            contact_id=contact_id,
            external_message_id=external_message_id,
            direction=direction,
            sent_at=sent_at,
            created_at=created_at,
            updated_at=updated_at,
            message_type=message_type,
            content=content,
            status=status,
            failure_reason=failure_reason,
            media_external_id=media_external_id,
            media_mime_type=media_mime_type,
            quoted_message_id=quoted_message_id,
        )

        integrations_messaging_message.additional_properties = d
        return integrations_messaging_message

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
