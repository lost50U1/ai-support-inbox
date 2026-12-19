from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.enums import ConversationStatus
from app.schemas.message import MessageRead


class ConversationCreate(BaseModel):
    customer_identifier: str
    subject: str | None = None


class ConversationRead(BaseModel):
    id: int
    workspace_id: int
    customer_identifier: str
    subject: str | None = None
    status: ConversationStatus
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ConversationDetailRead(ConversationRead):
    messages: list[MessageRead] = []
