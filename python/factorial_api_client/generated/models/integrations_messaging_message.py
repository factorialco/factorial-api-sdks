from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.integrations_messaging_message_direction import IntegrationsMessagingMessageDirection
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
    content: str | Unset = UNSET
    """ Text of an inbound text message; null for any other message """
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

        content = self.content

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
        if content is not UNSET:
            field_dict["content"] = content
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

        content = d.pop("content", UNSET)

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
            content=content,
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
