from enum import Enum


class IntegrationsMessagingMessageMessageType(str, Enum):
    DOCUMENT = "document"
    FLOW_REPLY = "flow_reply"
    OTHER = "other"
    TEXT = "text"

    def __str__(self) -> str:
        return str(self.value)
