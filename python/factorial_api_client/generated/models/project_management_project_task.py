from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.project_management_project_task_priority import ProjectManagementProjectTaskPriority
from ..models.project_management_project_task_status import ProjectManagementProjectTaskStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProjectManagementProjectTask")


@_attrs_define
class ProjectManagementProjectTask:
    id: str
    project_id: str
    """ The ID of the project linked to the project task """
    follow_up: bool
    """ If true, status changes related to the project will notify the author """
    label_ids: list[str]
    """ ids of the labels the task wears. Labels belong to the company and are shared by every project. """
    subproject_id: str | Unset = UNSET
    """ The ID of the subproject linked to the project task """
    task_id: str | Unset = UNSET
    """ The ID of the task linked to the project task, or null when the project task is a work item. """
    work_item_id: str | Unset = UNSET
    """ The ID of the work item behind the project task, or null when the project task is linked to a task. """
    name: str | Unset = UNSET
    """ The name of the project task, or null when its task or work item is gone """
    status: ProjectManagementProjectTaskStatus | Unset = UNSET
    """ The status of the project task, or null when its task or work item is gone """
    priority: ProjectManagementProjectTaskPriority | Unset = UNSET
    """ The priority of the project task, only for tasks created as work items. Null when it has none or the task is
    not a work item. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        project_id = self.project_id

        follow_up = self.follow_up

        label_ids = self.label_ids

        subproject_id = self.subproject_id

        task_id = self.task_id

        work_item_id = self.work_item_id

        name = self.name

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value if self.status is not None else None

        priority: str | Unset = UNSET
        if not isinstance(self.priority, Unset):
            priority = self.priority.value if self.priority is not None else None

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "project_id": project_id,
                "follow_up": follow_up,
                "label_ids": label_ids,
            }
        )
        if subproject_id is not UNSET:
            field_dict["subproject_id"] = subproject_id
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if work_item_id is not UNSET:
            field_dict["work_item_id"] = work_item_id
        if name is not UNSET:
            field_dict["name"] = name
        if status is not UNSET:
            field_dict["status"] = status
        if priority is not UNSET:
            field_dict["priority"] = priority

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        project_id = d.pop("project_id")

        follow_up = d.pop("follow_up")

        label_ids = cast(list[str], d.pop("label_ids"))

        subproject_id = d.pop("subproject_id", UNSET)

        task_id = d.pop("task_id", UNSET)

        work_item_id = d.pop("work_item_id", UNSET)

        name = d.pop("name", UNSET)

        _status = d.pop("status", UNSET)
        status: ProjectManagementProjectTaskStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ProjectManagementProjectTaskStatus(_status) if _status is not None else None

        _priority = d.pop("priority", UNSET)
        priority: ProjectManagementProjectTaskPriority | Unset
        if isinstance(_priority, Unset):
            priority = UNSET
        else:
            priority = ProjectManagementProjectTaskPriority(_priority) if _priority is not None else None

        project_management_project_task = cls(
            id=id,
            project_id=project_id,
            follow_up=follow_up,
            label_ids=label_ids,
            subproject_id=subproject_id,
            task_id=task_id,
            work_item_id=work_item_id,
            name=name,
            status=status,
            priority=priority,
        )

        project_management_project_task.additional_properties = d
        return project_management_project_task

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
