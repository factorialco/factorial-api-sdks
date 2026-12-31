from enum import Enum


class ProjectManagementProjectTaskStatus(str, Enum):
    BLOCKED = "blocked"
    DISCARDED = "discarded"
    DONE = "done"
    IN_PROGRESS = "in_progress"
    TODO = "todo"

    def __str__(self) -> str:
        return str(self.value)
