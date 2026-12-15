from enum import Enum


class PostApi20270101ResourcesIntegrationsMessagingMessagesRecordInboundBodyMessageType(str, Enum):
    OTHER = "other"
    TEXT = "text"

    def __str__(self) -> str:
        return str(self.value)
