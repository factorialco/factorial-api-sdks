from enum import Enum


class PostApi20270101ResourcesIntegrationsMessagingMessagesRecordStatusBodyStatus(str, Enum):
    DELIVERED = "delivered"
    FAILED = "failed"
    READ = "read"
    SENT = "sent"

    def __str__(self) -> str:
        return str(self.value)
