"""Nạp bộ công thức món Việt mẫu vào bảng `recipes` + `recipe_ingredients`.

Chạy:  python -m scripts.seed_recipes   (chạy seed_ingredients trước)
Idempotent: upsert theo source_url tổng hợp `seed://nutrimatch/recipe/<slug>`.
"""

from __future__ import annotations

from datetime import UTC, datetime

from app.db.models import Ingredient, Recipe, RecipeIngredient
from app.db.session import SessionLocal
from sqlalchemy import select
from sqlalchemy.orm import Session

from scripts.vn_recipes import RECIPES

SOURCE_SITE = "seed"


def _source_url(slug: str) -> str:
    return f"seed://nutrimatch/recipe/{slug}"


def seed(db: Session) -> tuple[int, int, list[str]]:
    created = updated = 0
    warnings: list[str] = []

    slug_to_id = {row.slug: row.id for row in db.scalars(select(Ingredient))}
    existing = {r.source_url: r for r in db.scalars(select(Recipe))}

    for data in RECIPES:
        url = _source_url(data["slug"])
        recipe = existing.get(url)
        if recipe is None:
            recipe = Recipe(source_url=url)
            db.add(recipe)
            created += 1
        else:
            updated += 1

        recipe.source_site = SOURCE_SITE
        recipe.title = data["title"]
        recipe.description = data["description"]
        recipe.image_url = data["image_url"]
        recipe.servings = data["servings"]
        recipe.prep_minutes = data["prep_minutes"]
        recipe.total_kcal = data["total_kcal"]
        recipe.protein_g = data["protein_g"]
        recipe.carb_g = data["carb_g"]
        recipe.fat_g = data["fat_g"]
        recipe.instructions = "\n".join(data["steps"])
        recipe.tips = "\n".join(data["tips"])
        recipe.scraped_at = datetime.now(UTC)

        # Ghi lại danh sách nguyên liệu (xoá cũ, thêm mới).
        recipe.ingredients.clear()
        db.flush()
        for item in data["ingredients"]:
            ing_id = slug_to_id.get(item["slug"])
            if ing_id is None:
                warnings.append(f"{data['slug']}: không tìm thấy nguyên liệu '{item['slug']}'")
                continue
            recipe.ingredients.append(
                RecipeIngredient(
                    ingredient_id=ing_id,
                    raw_text=item["raw_text"],
                    quantity=item["quantity"],
                    unit=item["unit"],
                )
            )

    db.commit()
    return created, updated, warnings


def main() -> None:
    with SessionLocal() as db:
        created, updated, warnings = seed(db)
    print(f"Seed công thức Việt: +{created} mới, ~{updated} cập nhật (tổng {len(RECIPES)}).")
    for w in warnings:
        print(f"  ⚠ {w}")


if __name__ == "__main__":
    main()
