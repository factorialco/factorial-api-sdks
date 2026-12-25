from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.job_catalog_node_type import JobCatalogNodeType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.job_catalog_node_full_path_to_root_item import JobCatalogNodeFullPathToRootItem


T = TypeVar("T", bound="JobCatalogNode")


@_attrs_define
class JobCatalogNode:
    type_: JobCatalogNodeType
    """ Type of the node. """
    uuid: str
    """ UUIDs of the node. """
    implicit: bool
    """ Whether the node is a placeholder the catalog keeps so that every role has a level and every root a family
    and a function. Implicit nodes carry no information of their own; readers that list the structure usually skip
    them. Only levels, functions and families can be implicit. """
    created_at: str
    """ Creation date of the node. """
    updated_at: str
    """ Update date of the node. """
    ancestor_uuid: str | Unset = UNSET
    """ UUID of the parent node. """
    name: str | Unset = UNSET
    """ Name of the node. """
    description: str | Unset = UNSET
    """ Description of the node in the Job Catalog. """
    leveled: bool | Unset = UNSET
    """ Roles only, null on other node types. False when the role has an implicit level (people sit on the role
    itself), true otherwise, including a role with no level yet. """
    implicit_level_uuid: str | Unset = UNSET
    """ Roles only, null on other node types. UUID of the implicit level of a non-leveled role, where its salary
    bands are stored; null when the role is leveled. """
    full_path_to_root: list[JobCatalogNodeFullPathToRootItem] | Unset = UNSET
    """ Array with the list of nodes tha compose full path from the current node to the root node. """
    job_catalog_title: str | Unset = UNSET
    """ Full title that represents the job position. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        uuid = self.uuid

        implicit = self.implicit

        created_at = self.created_at

        updated_at = self.updated_at

        ancestor_uuid = self.ancestor_uuid

        name = self.name

        description = self.description

        leveled = self.leveled

        implicit_level_uuid = self.implicit_level_uuid

        full_path_to_root: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.full_path_to_root, Unset):
            full_path_to_root = []
            for full_path_to_root_item_data in self.full_path_to_root:
                full_path_to_root_item = full_path_to_root_item_data.to_dict()
                full_path_to_root.append(full_path_to_root_item)

        job_catalog_title = self.job_catalog_title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "uuid": uuid,
                "implicit": implicit,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if ancestor_uuid is not UNSET:
            field_dict["ancestor_uuid"] = ancestor_uuid
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if leveled is not UNSET:
            field_dict["leveled"] = leveled
        if implicit_level_uuid is not UNSET:
            field_dict["implicit_level_uuid"] = implicit_level_uuid
        if full_path_to_root is not UNSET:
            field_dict["full_path_to_root"] = full_path_to_root
        if job_catalog_title is not UNSET:
            field_dict["job_catalog_title"] = job_catalog_title

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.job_catalog_node_full_path_to_root_item import (
            JobCatalogNodeFullPathToRootItem,
        )

        d = dict(src_dict)
        type_ = JobCatalogNodeType(d.pop("type"))

        uuid = d.pop("uuid")

        implicit = d.pop("implicit")

        created_at = d.pop("created_at")

        updated_at = d.pop("updated_at")

        ancestor_uuid = d.pop("ancestor_uuid", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        leveled = d.pop("leveled", UNSET)

        implicit_level_uuid = d.pop("implicit_level_uuid", UNSET)

        _full_path_to_root = d.pop("full_path_to_root", UNSET)
        full_path_to_root: list[JobCatalogNodeFullPathToRootItem] | Unset = UNSET
        if _full_path_to_root is not UNSET:
            full_path_to_root = []
            for full_path_to_root_item_data in _full_path_to_root:
                full_path_to_root_item = JobCatalogNodeFullPathToRootItem.from_dict(
                    full_path_to_root_item_data
                )

                full_path_to_root.append(full_path_to_root_item)

        job_catalog_title = d.pop("job_catalog_title", UNSET)

        job_catalog_node = cls(
            type_=type_,
            uuid=uuid,
            implicit=implicit,
            created_at=created_at,
            updated_at=updated_at,
            ancestor_uuid=ancestor_uuid,
            name=name,
            description=description,
            leveled=leveled,
            implicit_level_uuid=implicit_level_uuid,
            full_path_to_root=full_path_to_root,
            job_catalog_title=job_catalog_title,
        )

        job_catalog_node.additional_properties = d
        return job_catalog_node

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
