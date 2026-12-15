from enum import StrEnum


class DraftStatus(StrEnum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    SENT = "sent"


class ConversationStatus(StrEnum):
    OPEN = "open"
    CLOSED = "closed"
