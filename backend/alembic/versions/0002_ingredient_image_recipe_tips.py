"""ingredient.image_url + recipe.tips

Revision ID: 0002
Revises: 0001
Create Date: 2026-09-08
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0002"
down_revision: str | None = "0001"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column("ingredients", sa.Column("image_url", sa.String(500), nullable=True))
    op.add_column("recipes", sa.Column("tips", sa.Text(), nullable=True))


def downgrade() -> None:
    op.drop_column("recipes", "tips")
    op.drop_column("ingredients", "image_url")
