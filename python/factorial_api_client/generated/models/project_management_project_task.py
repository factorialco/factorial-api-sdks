from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.project_management_project_task_priority import ProjectManagementProjectTaskPriority
from ..models.project_management_project_task_status import ProjectManagementProjectTaskStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.project_management_project_task_attachments_item import (
        ProjectManagementProjectTaskAttachmentsItem,
    )


T = TypeVar("T", bound="ProjectManagementProjectTask")


@_attrs_define
class ProjectManagementProjectTask:
    id: str
    project_id: str
    """ The ID of the project linked to the project task """
    assignee_employee_ids: list[str]
    """ The employee ids of the project task's assignees, the ones a create or an update takes. """
    attachments: list[ProjectManagementProjectTaskAttachmentsItem]
    """ The files attached to the project task. Each url is signed and expires after 65 minutes, so read the task
    again to get a new one. """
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
    starts_on: str | Unset = UNSET
    """ The date the project task starts, or null when it has none. """
    due_on: str | Unset = UNSET
    """ The date the project task is due, or null when it has none. """
    completed_at: str | Unset = UNSET
    """ When the project task was completed, or null while it is not done. A discarded task is not completed. """
    content: str | Unset = UNSET
    """ The description of the project task, which may hold HTML, or null when it has none. """
    priority: ProjectManagementProjectTaskPriority | Unset = UNSET
    """ The priority of the project task, only for tasks created as work items. Null when it has none or the task is
    not a work item. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        project_id = self.project_id

        assignee_employee_ids = self.assignee_employee_ids

        attachments = []
        for attachments_item_data in self.attachments:
            attachments_item = attachments_item_data.to_dict()
            attachments.append(attachments_item)

        follow_up = self.follow_up

        label_ids = self.label_ids

        subproject_id = self.subproject_id

        task_id = self.task_id

        work_item_id = self.work_item_id

        name = self.name

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value if self.status is not None else None

        starts_on = self.starts_on

        due_on = self.due_on

        completed_at = self.completed_at

        content = self.content

        priority: str | Unset = UNSET
        if not isinstance(self.priority, Unset):
            priority = self.priority.value if self.priority is not None else None

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "project_id": project_id,
                "assignee_employee_ids": assignee_employee_ids,
                "attachments": attachments,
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
        if starts_on is not UNSET:
            field_dict["starts_on"] = starts_on
        if due_on is not UNSET:
            field_dict["due_on"] = due_on
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at
        if content is not UNSET:
            field_dict["content"] = content
        if priority is not UNSET:
            field_dict["priority"] = priority

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.project_management_project_task_attachments_item import (
            ProjectManagementProjectTaskAttachmentsItem,
        )

        d = dict(src_dict)
        id = d.pop("id")

        project_id = d.pop("project_id")

        assignee_employee_ids = cast(list[str], d.pop("assignee_employee_ids"))

        attachments = []
        _attachments = d.pop("attachments")
        for attachments_item_data in _attachments:
            attachments_item = ProjectManagementProjectTaskAttachmentsItem.from_dict(
                attachments_item_data
            )

            attachments.append(attachments_item)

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

        starts_on = d.pop("starts_on", UNSET)

        due_on = d.pop("due_on", UNSET)

        completed_at = d.pop("completed_at", UNSET)

        content = d.pop("content", UNSET)

        _priority = d.pop("priority", UNSET)
        priority: ProjectManagementProjectTaskPriority | Unset
        if isinstance(_priority, Unset):
            priority = UNSET
        else:
            priority = ProjectManagementProjectTaskPriority(_priority) if _priority is not None else None

        project_management_project_task = cls(
            id=id,
            project_id=project_id,
            assignee_employee_ids=assignee_employee_ids,
            attachments=attachments,
            follow_up=follow_up,
            label_ids=label_ids,
            subproject_id=subproject_id,
            task_id=task_id,
            work_item_id=work_item_id,
            name=name,
            status=status,
            starts_on=starts_on,
            due_on=due_on,
            completed_at=completed_at,
            content=content,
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
