"""Database models."""

from datetime import datetime
from py_sql_sandbox.models.base import BaseORM
from sqlalchemy import DateTime, LargeBinary, ForeignKey
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
)


class UserORM(BaseORM):
    """A user."""

    __tablename__ = "users"

    id: Mapped[str] = mapped_column("id", primary_key=True)
    """ID of the user."""

    last_activity: Mapped[datetime | None] = mapped_column(
        "last_activity", DateTime(timezone=True)
    )
    """Last seen user activity."""


class RefreshTokenORM(BaseORM):
    """Refresh token for OIDC."""

    __tablename__ = "refresh_tokens"

    id: Mapped[str] = mapped_column("id", primary_key=True)
    """ID of the refresh token."""

    user_id: Mapped[str] = mapped_column(
        "user_id", ForeignKey(UserORM.id, ondelete="CASCADE"), index=True
    )
    """User ID the token's subject."""

    value: Mapped[bytes] = mapped_column("value", LargeBinary(), nullable=False)
    """Raw value of the refresh token.
    
    The value may be encrypted.
    """

    expires_at: Mapped[datetime | None] = mapped_column(
        "expires_at", DateTime(timezone=True)
    )
    """Token expiry."""

    token_url: Mapped[str] = mapped_column("token_url")
    """URL used to refresh tokens."""

    provider_id: Mapped[str] = mapped_column("provider_id")
    """ID of the OIDC authentication server."""
