from enum import Enum


class IntegrationsMessagingMessageFailureReason(str, Enum):
    INVALID_PHONE = "invalid_phone"
    INVALID_TEMPLATE_PARAMETERS = "invalid_template_parameters"
    MISSING_PHONE = "missing_phone"
    MISSING_TEMPLATE_PARAMETERS = "missing_template_parameters"
    NOT_CONFIGURED = "not_configured"
    NOT_SENT = "not_sent"
    OPTED_OUT = "opted_out"
    PAYMENT_REQUIRED = "payment_required"
    RATE_LIMITED = "rate_limited"
    RECIPIENT_NOT_ON_WHATSAPP = "recipient_not_on_whatsapp"
    RECONNECT_REQUIRED = "reconnect_required"
    TEMPLATE_DISABLED = "template_disabled"
    TEMPLATE_NOT_APPROVED = "template_not_approved"
    TEMPLATE_NOT_FOUND = "template_not_found"
    TEMPLATE_NOT_SUPPORTED = "template_not_supported"
    TEMPLATE_PAUSED = "template_paused"
    TEMPLATE_REJECTED = "template_rejected"
    TEMPORARILY_UNAVAILABLE = "temporarily_unavailable"
    UNCONFIRMED = "unconfirmed"
    WINDOW_CLOSED = "window_closed"

    def __str__(self) -> str:
        return str(self.value)
