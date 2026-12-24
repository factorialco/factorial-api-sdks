from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.post_api_20270101_resources_integrations_messaging_messages_record_status_body_status import (
    PostApi20270101ResourcesIntegrationsMessagingMessagesRecordStatusBodyStatus,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostApi20270101ResourcesIntegrationsMessagingMessagesRecordStatusBody")


@_attrs_define
class PostApi20270101ResourcesIntegrationsMessagingMessagesRecordStatusBody:
    external_message_id: str
    """ Id the channel assigned to a message the company sent. When no message the company sent through this app has
    that id yet, the call answers 404 and nothing is stored: the status may have arrived before the send stored the
    id, so it is worth retrying for up to 5 minutes. After that, the 404 is final. """
    status: PostApi20270101ResourcesIntegrationsMessagingMessagesRecordStatusBodyStatus
    """ The status the channel reported: sent, delivered, read or failed (pending is rejected). Statuses only move
    forward (sent, then delivered, then read), and failed is only taken before the message was delivered and is
    final. A status that does not move the message forward, or one already recorded, answers the message unchanged.
    """
    failure_reason: str | Unset = UNSET
    """ Why the message failed, read only when status is failed. A missing value, or one that is not a
    failure_reason of the message, is stored as not_sent. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        external_message_id = self.external_message_id

        status = self.status.value

        failure_reason = self.failure_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "external_message_id": external_message_id,
                "status": status,
            }
        )
        if failure_reason is not UNSET:
            field_dict["failure_reason"] = failure_reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        external_message_id = d.pop("external_message_id")

        status = PostApi20270101ResourcesIntegrationsMessagingMessagesRecordStatusBodyStatus(
            d.pop("status")
        )

        failure_reason = d.pop("failure_reason", UNSET)

        post_api_20270101_resources_integrations_messaging_messages_record_status_body = cls(
            external_message_id=external_message_id,
            status=status,
            failure_reason=failure_reason,
        )

        post_api_20270101_resources_integrations_messaging_messages_record_status_body.additional_properties = d
        return post_api_20270101_resources_integrations_messaging_messages_record_status_body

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
