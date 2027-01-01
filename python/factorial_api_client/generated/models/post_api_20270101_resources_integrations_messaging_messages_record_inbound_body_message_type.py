from enum import Enum


class PostApi20270101ResourcesIntegrationsMessagingMessagesRecordInboundBodyMessageType(str, Enum):
    DOCUMENT = "document"
    FLOW_REPLY = "flow_reply"
    OTHER = "other"
    TEXT = "text"

    def __str__(self) -> str:
        return str(self.value)
