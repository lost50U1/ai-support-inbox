from __future__ import annotations

import typing

if typing.TYPE_CHECKING:
    from app.models.conversation import Conversation
    from app.models.user import User

from datetime import UTC, datetime

from sqlalchemy import DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db import Base


class Workspace(Base):
    __tablename__ = "workspaces"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255))
    workspace_key: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    webhook_secret: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC)
    )

    users: Mapped[list[User]] = relationship(
        "User", back_populates="workspace", cascade="all, delete-orphan"
    )

    conversations: Mapped[list[Conversation]] = relationship(
        "Conversation", back_populates="workspace", cascade="all, delete-orphan"
    )
