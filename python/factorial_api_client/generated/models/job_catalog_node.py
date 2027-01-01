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
    and a function. Always true or false. Only levels, functions and families can be implicit, so it is false on
    every role and on the root. An implicit node carries no information of its own and is named after the node it
    stands in for. An implicit level takes the name of its role, and a rename of the role renames it too. An
    implicit family or function takes the name of the company when it becomes implicit, and a later rename of the
    company does not rename it. For example, in a catalog of roles only, with no families, functions or levels, the
    role Cook of the company Acme is stored as the family Acme (implicit), the function Acme (implicit), the role
    Cook (leveled false) and the level Cook (implicit). To list the structure as the company sees it, skip the nodes
    with implicit true, or read with exclude_implicit. Keep them when resolving a stored reference, since the job
    catalog node of a contract of Cook is its implicit level. """
    created_at: str
    """ Creation date of the node. """
    updated_at: str
    """ Update date of the node. """
    ancestor_uuid: str | Unset = UNSET
    """ UUID of the node this node hangs from. Without exclude_implicit, the parent it is stored under, which can be
    an implicit node. With exclude_implicit, the nearest ancestor that is not implicit, so it never names a node the
    read leaves out; that is the root for a role of a catalog that shows only roles, or for a function of a catalog
    that shows no families. A node whose parent is not implicit keeps its parent in both reads. Null on the root.
    """
    name: str | Unset = UNSET
    """ Name of the node. """
    description: str | Unset = UNSET
    """ Description of the node in the Job Catalog. """
    leveled: bool | Unset = UNSET
    """ Roles only, null on other node types. False when the role has no levels of its own and keeps its people and
    salary bands on an implicit level, named like the role (see implicit_level_uuid); true otherwise, including a
    leveled role with no level yet. """
    implicit_level_uuid: str | Unset = UNSET
    """ Roles only, null on other node types. UUID of the implicit level of a non-leveled role, where its salary
    bands are stored; null when the role is leveled. """
    full_path_to_root: list[JobCatalogNodeFullPathToRootItem] | Unset = UNSET
    """ The nodes from this node up to the root, this node first, each with its uuid, name, description and implicit
    flag. Returned when include_full_path is true. An implicit segment stands in for a layer the company does not
    use; with exclude_implicit those segments are left out. For the level Cook of a role without levels in a catalog
    of roles only of the company Acme, the path is the level Cook (implicit), the role Cook, the function Acme
    (implicit), the family Acme (implicit) and the root Acme. """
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
