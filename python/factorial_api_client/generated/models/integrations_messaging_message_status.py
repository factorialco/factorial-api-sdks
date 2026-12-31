from enum import Enum


class IntegrationsMessagingMessageStatus(str, Enum):
    DELIVERED = "delivered"
    FAILED = "failed"
    PENDING = "pending"
    READ = "read"
    SENT = "sent"

    def __str__(self) -> str:
        return str(self.value)
