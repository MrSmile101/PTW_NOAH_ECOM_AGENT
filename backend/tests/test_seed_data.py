"""Kiểm tra tính toàn vẹn của bộ nguyên liệu + công thức Việt (không cần DB)."""

from app.db.models import INGREDIENT_CATEGORIES
from scripts.vn_ingredients import INGREDIENTS
from scripts.vn_recipes import RECIPES


# --- Nguyên liệu ---
def test_ingredient_count_is_rich_enough():
    assert len(INGREDIENTS) >= 60


def test_slugs_are_unique_and_ascii():
    slugs = [i["slug"] for i in INGREDIENTS]
    assert len(slugs) == len(set(slugs))
    for slug in slugs:
        assert slug.isascii()
        assert slug == slug.lower()
        assert " " not in slug


def test_names_are_unique():
    names = [i["name"] for i in INGREDIENTS]
    assert len(names) == len(set(names))


def test_categories_are_valid():
    for i in INGREDIENTS:
        assert i["category"] in INGREDIENT_CATEGORIES


def test_macros_are_non_negative():
    for i in INGREDIENTS:
        for key in ("kcal_per_100g", "protein_per_100g", "carb_per_100g", "fat_per_100g"):
            assert i[key] >= 0


def test_image_urls_are_https_when_present():
    have_image = [i for i in INGREDIENTS if i["image_url"]]
    assert len(have_image) >= 30  # phần lớn nguyên liệu phổ thông có ảnh
    for i in have_image:
        assert i["image_url"].startswith("https://")


def test_core_vietnamese_ingredients_present():
    slugs = {i["slug"] for i in INGREDIENTS}
    for must_have in {"nuoc-mam", "mam-tom", "sa", "rieng", "hanh-tim", "thit-ba-chi", "ca-loc"}:
        assert must_have in slugs


def test_basic_condiments_flagged_staple():
    by_slug = {i["slug"]: i for i in INGREDIENTS}
    for staple in {"nuoc-mam", "muoi", "duong", "dau-an", "tieu", "toi"}:
        assert by_slug[staple]["is_staple"] is True


# --- Công thức ---
def test_recipe_count():
    assert len(RECIPES) >= 12


def test_recipe_slugs_unique():
    slugs = [r["slug"] for r in RECIPES]
    assert len(slugs) == len(set(slugs))


def test_recipe_ingredients_reference_known_slugs():
    known = {i["slug"] for i in INGREDIENTS}
    for r in RECIPES:
        assert r["ingredients"], f"{r['slug']} không có nguyên liệu"
        for item in r["ingredients"]:
            assert item["slug"] in known, f"{r['slug']} -> nguyên liệu lạ '{item['slug']}'"


def test_recipe_has_steps_and_tips():
    for r in RECIPES:
        assert len(r["steps"]) >= 2
        assert len(r["tips"]) >= 1
        assert r["servings"] > 0
        assert r["total_kcal"] > 0
