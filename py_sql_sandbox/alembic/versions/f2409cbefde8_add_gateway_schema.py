"""add gateway schema

Revision ID: f2409cbefde8
Revises:
Create Date: 2026-03-25 12:36:40.521801

"""

from typing import Sequence

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "f2409cbefde8"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute(sa.text("CREATE SCHEMA IF NOT EXISTS gateway"))


def downgrade() -> None:
    """Downgrade schema."""
    op.execute(sa.text("ROP SCHEMA IF EXISTS gateway"))
