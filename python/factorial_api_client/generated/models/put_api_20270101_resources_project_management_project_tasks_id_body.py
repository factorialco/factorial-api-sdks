from __future__ import annotations

from collections.abc import Mapping
from io import BytesIO
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.put_api_20270101_resources_project_management_project_tasks_id_body_priority import (
    PutApi20270101ResourcesProjectManagementProjectTasksIdBodyPriority,
)
from ..models.put_api_20270101_resources_project_management_project_tasks_id_body_status import (
    PutApi20270101ResourcesProjectManagementProjectTasksIdBodyStatus,
)
from ..types import UNSET, File, FileTypes, Unset

T = TypeVar("T", bound="PutApi20270101ResourcesProjectManagementProjectTasksIdBody")


@_attrs_define
class PutApi20270101ResourcesProjectManagementProjectTasksIdBody:
    id: str
    """ The ID of the project task to update """
    name: str
    """ The name of the project task """
    project_id: str
    """ The ID of the project where the task belongs """
    content: str | Unset = UNSET
    """ The content/description of the project task. Left out, it stays as it is; null removes it """
    starts_on: str | Unset = UNSET
    """ The date when the project task starts. Left out, it stays as it is; null removes it """
    follow_up: bool | Unset = UNSET
    """ If true, status changes related to the project will notify the author """
    due_on: str | Unset = UNSET
    """ The date when the project task will be due. Left out, it stays as it is; null removes it """
    assignee_employee_ids: list[str] | Unset = UNSET
    """ The value of the assignee employee ids of the project task """
    subproject_id: str | Unset = UNSET
    """ The ID of the subproject where the project task belongs. Left out, it stays as it is, unless the task moves
    to another project; null takes the task out of it """
    label_ids: list[str] | Unset = UNSET
    """ ids of the labels the task should end up wearing. Absent leaves them alone; an empty list takes them all
    off. """
    files_to_add: list[File] | Unset = UNSET
    """ Array of files to add to the project task """
    files_to_remove: list[str] | Unset = UNSET
    """ Array of files to remove from the project task """
    status: PutApi20270101ResourcesProjectManagementProjectTasksIdBodyStatus | Unset = UNSET
    """ The status of the project task """
    priority: PutApi20270101ResourcesProjectManagementProjectTasksIdBodyPriority | Unset = UNSET
    """ The new priority of the project task, only for tasks created as work items. Leave it empty to keep the
    current one. """
    clear_priority: bool | Unset = UNSET
    """ If true, removes the priority of the project task, only for tasks created as work items. Cannot be sent with
    `priority`. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        project_id = self.project_id

        content = self.content

        starts_on = self.starts_on

        follow_up = self.follow_up

        due_on = self.due_on

        assignee_employee_ids: list[str] | Unset = UNSET
        if not isinstance(self.assignee_employee_ids, Unset):
            assignee_employee_ids = self.assignee_employee_ids

        subproject_id = self.subproject_id

        label_ids: list[str] | Unset = UNSET
        if not isinstance(self.label_ids, Unset):
            label_ids = self.label_ids

        files_to_add: list[FileTypes] | Unset = UNSET
        if not isinstance(self.files_to_add, Unset):
            files_to_add = []
            for files_to_add_item_data in self.files_to_add:
                files_to_add_item = files_to_add_item_data.to_tuple()

                files_to_add.append(files_to_add_item)

        files_to_remove: list[str] | Unset = UNSET
        if not isinstance(self.files_to_remove, Unset):
            files_to_remove = self.files_to_remove

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value if self.status is not None else None

        priority: str | Unset = UNSET
        if not isinstance(self.priority, Unset):
            priority = self.priority.value if self.priority is not None else None

        clear_priority = self.clear_priority

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "project_id": project_id,
            }
        )
        if content is not UNSET:
            field_dict["content"] = content
        if starts_on is not UNSET:
            field_dict["starts_on"] = starts_on
        if follow_up is not UNSET:
            field_dict["follow_up"] = follow_up
        if due_on is not UNSET:
            field_dict["due_on"] = due_on
        if assignee_employee_ids is not UNSET:
            field_dict["assignee_employee_ids[]"] = assignee_employee_ids
        if subproject_id is not UNSET:
            field_dict["subproject_id"] = subproject_id
        if label_ids is not UNSET:
            field_dict["label_ids[]"] = label_ids
        if files_to_add is not UNSET:
            field_dict["files_to_add[]"] = files_to_add
        if files_to_remove is not UNSET:
            field_dict["files_to_remove[]"] = files_to_remove
        if status is not UNSET:
            field_dict["status"] = status
        if priority is not UNSET:
            field_dict["priority"] = priority
        if clear_priority is not UNSET:
            field_dict["clear_priority"] = clear_priority

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("id", (None, str(self.id).encode(), "text/plain")))

        files.append(("name", (None, str(self.name).encode(), "text/plain")))

        files.append(("project_id", (None, str(self.project_id).encode(), "text/plain")))

        if not isinstance(self.content, Unset):
            files.append(("content", (None, str(self.content).encode(), "text/plain")))

        if not isinstance(self.starts_on, Unset):
            files.append(("starts_on", (None, str(self.starts_on).encode(), "text/plain")))

        if not isinstance(self.follow_up, Unset):
            files.append(("follow_up", (None, str(self.follow_up).encode(), "text/plain")))

        if not isinstance(self.due_on, Unset):
            files.append(("due_on", (None, str(self.due_on).encode(), "text/plain")))

        if not isinstance(self.assignee_employee_ids, Unset):
            for assignee_employee_ids_item_element in self.assignee_employee_ids:
                files.append(
                    (
                        "assignee_employee_ids[]",
                        (None, str(assignee_employee_ids_item_element).encode(), "text/plain"),
                    )
                )

        if not isinstance(self.subproject_id, Unset):
            files.append(("subproject_id", (None, str(self.subproject_id).encode(), "text/plain")))

        if not isinstance(self.label_ids, Unset):
            for label_ids_item_element in self.label_ids:
                files.append(
                    ("label_ids[]", (None, str(label_ids_item_element).encode(), "text/plain"))
                )

        if not isinstance(self.files_to_add, Unset):
            for files_to_add_item_element in self.files_to_add:
                files.append(("files_to_add[]", files_to_add_item_element.to_tuple()))

        if not isinstance(self.files_to_remove, Unset):
            for files_to_remove_item_element in self.files_to_remove:
                files.append(
                    (
                        "files_to_remove[]",
                        (None, str(files_to_remove_item_element).encode(), "text/plain"),
                    )
                )

        if not isinstance(self.status, Unset):
            files.append(("status", (None, str(self.status.value).encode(), "text/plain")))

        if not isinstance(self.priority, Unset):
            files.append(("priority", (None, str(self.priority.value).encode(), "text/plain")))

        if not isinstance(self.clear_priority, Unset):
            files.append(
                ("clear_priority", (None, str(self.clear_priority).encode(), "text/plain"))
            )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        project_id = d.pop("project_id")

        content = d.pop("content", UNSET)

        starts_on = d.pop("starts_on", UNSET)

        follow_up = d.pop("follow_up", UNSET)

        due_on = d.pop("due_on", UNSET)

        assignee_employee_ids = cast(list[str], d.pop("assignee_employee_ids[]", UNSET))

        subproject_id = d.pop("subproject_id", UNSET)

        label_ids = cast(list[str], d.pop("label_ids[]", UNSET))

        _files_to_add = d.pop("files_to_add[]", UNSET)
        files_to_add: list[File] | Unset = UNSET
        if _files_to_add is not UNSET:
            files_to_add = []
            for files_to_add_item_data in _files_to_add:
                files_to_add_item = File(payload=BytesIO(files_to_add_item_data))

                files_to_add.append(files_to_add_item)

        files_to_remove = cast(list[str], d.pop("files_to_remove[]", UNSET))

        _status = d.pop("status", UNSET)
        status: PutApi20270101ResourcesProjectManagementProjectTasksIdBodyStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = PutApi20270101ResourcesProjectManagementProjectTasksIdBodyStatus(_status) if _status is not None else None

        _priority = d.pop("priority", UNSET)
        priority: PutApi20270101ResourcesProjectManagementProjectTasksIdBodyPriority | Unset
        if isinstance(_priority, Unset):
            priority = UNSET
        else:
            priority = PutApi20270101ResourcesProjectManagementProjectTasksIdBodyPriority(_priority) if _priority is not None else None

        clear_priority = d.pop("clear_priority", UNSET)

        put_api_20270101_resources_project_management_project_tasks_id_body = cls(
            id=id,
            name=name,
            project_id=project_id,
            content=content,
            starts_on=starts_on,
            follow_up=follow_up,
            due_on=due_on,
            assignee_employee_ids=assignee_employee_ids,
            subproject_id=subproject_id,
            label_ids=label_ids,
            files_to_add=files_to_add,
            files_to_remove=files_to_remove,
            status=status,
            priority=priority,
            clear_priority=clear_priority,
        )

        put_api_20270101_resources_project_management_project_tasks_id_body.additional_properties = d
        return put_api_20270101_resources_project_management_project_tasks_id_body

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
