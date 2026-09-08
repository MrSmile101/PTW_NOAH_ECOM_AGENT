"""initial schema — 8 bảng lõi + pg_trgm

Revision ID: 0001
Revises:
Create Date: 2026-09-07

Ghi chú: migration đầu được viết tay khớp app/db/models.py.
Sau khi có DB, có thể chạy `alembic revision --autogenerate -m "sync"` để đối chiếu.
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "0001"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

_ts = sa.text("now()")


def upgrade() -> None:
    op.execute("CREATE EXTENSION IF NOT EXISTS pg_trgm")

    op.create_table(
        "ingredients",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("name", sa.String(120), nullable=False),
        sa.Column("slug", sa.String(120), nullable=False),
        sa.Column("category", sa.String(32), nullable=False),
        sa.Column(
            "aliases",
            postgresql.ARRAY(sa.String(120)),
            nullable=False,
            server_default=sa.text("'{}'::varchar[]"),
        ),
        sa.Column("is_staple", sa.Boolean, nullable=False, server_default=sa.false()),
        sa.Column("kcal_per_100g", sa.Float),
        sa.Column("protein_per_100g", sa.Float),
        sa.Column("carb_per_100g", sa.Float),
        sa.Column("fat_per_100g", sa.Float),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=_ts),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=_ts),
    )
    op.create_index("ix_ingredients_name", "ingredients", ["name"], unique=True)
    op.create_index("ix_ingredients_slug", "ingredients", ["slug"], unique=True)
    op.create_index("ix_ingredients_category", "ingredients", ["category"])

    op.create_table(
        "recipes",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("source_url", sa.String(500), nullable=False),
        sa.Column("source_site", sa.String(80)),
        sa.Column("title", sa.String(255), nullable=False),
        sa.Column("description", sa.Text),
        sa.Column("instructions", sa.Text),
        sa.Column("image_url", sa.String(500)),
        sa.Column("servings", sa.Integer),
        sa.Column("prep_minutes", sa.Integer),
        sa.Column("total_kcal", sa.Float),
        sa.Column("protein_g", sa.Float),
        sa.Column("carb_g", sa.Float),
        sa.Column("fat_g", sa.Float),
        sa.Column("scraped_at", sa.DateTime(timezone=True)),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=_ts),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=_ts),
    )
    op.create_index("ix_recipes_source_url", "recipes", ["source_url"], unique=True)
    op.create_index("ix_recipes_source_site", "recipes", ["source_site"])
    op.create_index("ix_recipes_title", "recipes", ["title"])

    op.create_table(
        "recipe_ingredients",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column(
            "recipe_id",
            sa.Integer,
            sa.ForeignKey("recipes.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column(
            "ingredient_id",
            sa.Integer,
            sa.ForeignKey("ingredients.id", ondelete="SET NULL"),
        ),
        sa.Column("raw_text", sa.String(255)),
        sa.Column("quantity", sa.Numeric(10, 2)),
        sa.Column("unit", sa.String(32)),
        sa.UniqueConstraint("recipe_id", "ingredient_id", name="uq_recipe_ingredient"),
    )
    op.create_index("ix_recipe_ingredients_recipe_id", "recipe_ingredients", ["recipe_id"])
    op.create_index("ix_recipe_ingredients_ingredient_id", "recipe_ingredients", ["ingredient_id"])

    op.create_table(
        "users",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("email", sa.String(255), nullable=False),
        sa.Column("hashed_password", sa.String(255), nullable=False),
        sa.Column("is_active", sa.Boolean, nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=_ts),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=_ts),
    )
    op.create_index("ix_users_email", "users", ["email"], unique=True)

    op.create_table(
        "user_profiles",
        sa.Column(
            "user_id",
            sa.Integer,
            sa.ForeignKey("users.id", ondelete="CASCADE"),
            primary_key=True,
        ),
        sa.Column("age", sa.Integer),
        sa.Column("sex", sa.String(8)),
        sa.Column("height_cm", sa.Float),
        sa.Column("weight_kg", sa.Float),
        sa.Column("activity_level", sa.String(16)),
        sa.Column("goal", sa.String(8)),
        sa.Column("target_kcal", sa.Float),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=_ts),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=_ts),
    )

    op.create_table(
        "weight_logs",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column(
            "user_id", sa.Integer, sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False
        ),
        sa.Column("log_date", sa.Date, nullable=False),
        sa.Column("weight_kg", sa.Float, nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=_ts),
        sa.UniqueConstraint("user_id", "log_date", name="uq_weight_user_date"),
    )
    op.create_index("ix_weight_logs_user_id", "weight_logs", ["user_id"])
    op.create_index("ix_weight_logs_log_date", "weight_logs", ["log_date"])

    op.create_table(
        "food_logs",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column(
            "user_id", sa.Integer, sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False
        ),
        sa.Column("log_date", sa.Date, nullable=False),
        sa.Column("recipe_id", sa.Integer, sa.ForeignKey("recipes.id", ondelete="SET NULL")),
        sa.Column("custom_name", sa.String(255)),
        sa.Column("servings", sa.Float, nullable=False, server_default=sa.text("1.0")),
        sa.Column("kcal", sa.Float, nullable=False),
        sa.Column("protein_g", sa.Float),
        sa.Column("carb_g", sa.Float),
        sa.Column("fat_g", sa.Float),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=_ts),
    )
    op.create_index("ix_food_logs_user_id", "food_logs", ["user_id"])
    op.create_index("ix_food_logs_log_date", "food_logs", ["log_date"])

    op.create_table(
        "pantry_items",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column(
            "user_id", sa.Integer, sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False
        ),
        sa.Column(
            "ingredient_id",
            sa.Integer,
            sa.ForeignKey("ingredients.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("checked_at", sa.DateTime(timezone=True), nullable=False, server_default=_ts),
        sa.UniqueConstraint("user_id", "ingredient_id", name="uq_pantry_user_ingredient"),
    )
    op.create_index("ix_pantry_items_user_id", "pantry_items", ["user_id"])
    op.create_index("ix_pantry_items_ingredient_id", "pantry_items", ["ingredient_id"])

    # Trigram index cho tìm kiếm nguyên liệu & công thức (claude.md §2).
    op.execute("CREATE INDEX ix_ingredients_name_trgm ON ingredients USING gin (name gin_trgm_ops)")
    op.execute("CREATE INDEX ix_recipes_title_trgm ON recipes USING gin (title gin_trgm_ops)")


def downgrade() -> None:
    op.drop_table("pantry_items")
    op.drop_table("food_logs")
    op.drop_table("weight_logs")
    op.drop_table("user_profiles")
    op.drop_table("users")
    op.drop_table("recipe_ingredients")
    op.drop_table("recipes")
    op.drop_table("ingredients")
