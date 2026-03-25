"""add users table

Revision ID: a474ed58fc5d
Revises: f2409cbefde8
Create Date: 2026-03-25 12:34:55.877422

"""

from typing import Sequence

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "a474ed58fc5d"
down_revision: str | Sequence[str] | None = "f2409cbefde8"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "users",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("last_activity", sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        schema="gateway",
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("users", schema="gateway")
