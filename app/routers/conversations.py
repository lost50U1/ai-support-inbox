from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.db import get_db
from app.models.conversation import Conversation
from app.schemas.conversation import ConversationDetailRead, ConversationRead

router = APIRouter()


@router.get(
    "/conversations", tags=["conversations"], response_model=list[ConversationRead]
)
def read_conversations(db: Annotated[Session, Depends(get_db)]):
    result = db.execute(select(Conversation))
    return result.scalars().all()


@router.get(
    "/conversations/{id}", tags=["conversations"], response_model=ConversationDetailRead
)
def read_conversation(id: int, db: Annotated[Session, Depends(get_db)]):
    result = db.execute(
        select(Conversation)
        .where(Conversation.id == id)
        .options(selectinload(Conversation.messages))
    )
    conversation = result.scalars().first()
    if not conversation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Conversation not found"
        )
    return conversation
