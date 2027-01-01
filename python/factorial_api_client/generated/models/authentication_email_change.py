from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AuthenticationEmailChange")


@_attrs_define
class AuthenticationEmailChange:
    id: str
    """ employee identifier, refers to /employees/employees endpoint. """
    company_id: str
    """ company identifier. """
    login_email: str | Unset = UNSET
    """ the email the employee currently logs in with. It only changes once the email change is confirmed. """
    unconfirmed_login_email: str | Unset = UNSET
    """ the email waiting for confirmation, or null when there is no pending email change. """
    forced: bool | Unset = UNSET
    """ Whether the request bypasses recipient confirmation for a confirmed employee. Null when the operation does
    not request a confirmed employee's access transfer. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        company_id = self.company_id

        login_email = self.login_email

        unconfirmed_login_email = self.unconfirmed_login_email

        forced = self.forced

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "company_id": company_id,
            }
        )
        if login_email is not UNSET:
            field_dict["login_email"] = login_email
        if unconfirmed_login_email is not UNSET:
            field_dict["unconfirmed_login_email"] = unconfirmed_login_email
        if forced is not UNSET:
            field_dict["forced"] = forced

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        company_id = d.pop("company_id")

        login_email = d.pop("login_email", UNSET)

        unconfirmed_login_email = d.pop("unconfirmed_login_email", UNSET)

        forced = d.pop("forced", UNSET)

        authentication_email_change = cls(
            id=id,
            company_id=company_id,
            login_email=login_email,
            unconfirmed_login_email=unconfirmed_login_email,
            forced=forced,
        )

        authentication_email_change.additional_properties = d
        return authentication_email_change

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
