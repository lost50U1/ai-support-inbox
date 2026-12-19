from datetime import datetime

from pydantic import BaseModel, ConfigDict


class MessageCreate(BaseModel):
    sender_type: str
    body: str
    external_message_id: str | None = None


class MessageRead(BaseModel):
    id: int
    workspace_id: int
    conversation_id: int
    sender_type: str
    body: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
