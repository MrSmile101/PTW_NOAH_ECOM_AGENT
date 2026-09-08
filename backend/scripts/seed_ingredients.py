"""Nạp bộ nguyên liệu Việt vào bảng `ingredients`.

Chạy:  python -m scripts.seed_ingredients
Idempotent: upsert theo `slug` — chạy lại chỉ cập nhật macro/aliases, không nhân bản.
"""

from __future__ import annotations

from app.db.models import Ingredient
from app.db.session import SessionLocal
from sqlalchemy import select
from sqlalchemy.orm import Session

from scripts.vn_ingredients import INGREDIENTS


def seed(db: Session) -> tuple[int, int]:
    created = updated = 0
    existing = {i.slug: i for i in db.scalars(select(Ingredient))}

    for row in INGREDIENTS:
        current = existing.get(row["slug"])
        if current is None:
            db.add(Ingredient(**row))
            created += 1
        else:
            current.name = row["name"]
            current.category = row["category"]
            current.aliases = row["aliases"]
            current.is_staple = row["is_staple"]
            current.image_url = row["image_url"]
            current.kcal_per_100g = row["kcal_per_100g"]
            current.protein_per_100g = row["protein_per_100g"]
            current.carb_per_100g = row["carb_per_100g"]
            current.fat_per_100g = row["fat_per_100g"]
            updated += 1

    db.commit()
    return created, updated


def main() -> None:
    with SessionLocal() as db:
        created, updated = seed(db)
    print(f"Seed nguyên liệu Việt: +{created} mới, ~{updated} cập nhật (tổng {len(INGREDIENTS)}).")


if __name__ == "__main__":
    main()
