from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.core.matching import RecipeForMatch, rank_recipes
from app.db.models import Ingredient, Recipe, RecipeIngredient
from app.db.session import get_db
from app.schemas.recipe import (
    IngredientMini,
    RecipeDetail,
    RecipeIngredientRead,
    RecipeMatch,
    RecipeMatchRequest,
    RecipeSummary,
)

router = APIRouter(prefix="/recipes", tags=["recipes"])


def _lines(text: str | None) -> list[str]:
    return [ln.strip() for ln in (text or "").splitlines() if ln.strip()]


def _summary(r: Recipe) -> RecipeSummary:
    return RecipeSummary(
        id=r.id,
        title=r.title,
        description=r.description,
        image_url=r.image_url,
        servings=r.servings,
        prep_minutes=r.prep_minutes,
        total_kcal=r.total_kcal,
    )


@router.get("", response_model=list[RecipeSummary])
def list_recipes(
    db: Session = Depends(get_db),
    limit: int = Query(default=50, le=200),
) -> list[RecipeSummary]:
    recipes = db.scalars(select(Recipe).order_by(Recipe.title).limit(limit))
    return [_summary(r) for r in recipes]


@router.post("/match", response_model=list[RecipeMatch])
def match_recipes(payload: RecipeMatchRequest, db: Session = Depends(get_db)) -> list[RecipeMatch]:
    """Từ tập nguyên liệu có sẵn -> xếp hạng công thức nấu được (core/matching.py)."""
    pantry_ids = frozenset(payload.ingredient_ids)

    recipes = db.scalars(select(Recipe).options(selectinload(Recipe.ingredients))).all()
    staple_ids = {
        i.id for i in db.scalars(select(Ingredient).where(Ingredient.is_staple.is_(True)))
    }

    for_match: list[RecipeForMatch] = []
    by_id: dict[int, Recipe] = {}
    for r in recipes:
        ing_ids = frozenset(ri.ingredient_id for ri in r.ingredients if ri.ingredient_id)
        if not ing_ids:
            continue
        by_id[r.id] = r
        for_match.append(
            RecipeForMatch(
                recipe_id=r.id,
                title=r.title,
                ingredient_ids=ing_ids,
                staple_ingredient_ids=frozenset(ing_ids & staple_ids),
                prep_minutes=r.prep_minutes,
            )
        )

    ranked = rank_recipes(
        for_match, pantry_ids, limit=payload.limit, min_coverage=payload.min_coverage
    )

    missing_ids = {mid for res in ranked for mid in res.missing_ids}
    ingredients_by_id = {
        i.id: i for i in db.scalars(select(Ingredient).where(Ingredient.id.in_(missing_ids)))
    }

    out: list[RecipeMatch] = []
    for res in ranked:
        out.append(
            RecipeMatch(
                recipe=_summary(by_id[res.recipe_id]),
                total=res.total,
                matched=res.matched,
                coverage=res.coverage,
                missing=[
                    IngredientMini.model_validate(ingredients_by_id[mid])
                    for mid in res.missing_ids
                    if mid in ingredients_by_id
                ],
            )
        )
    return out


@router.get("/{recipe_id}", response_model=RecipeDetail)
def get_recipe(recipe_id: int, db: Session = Depends(get_db)) -> RecipeDetail:
    recipe = db.scalars(
        select(Recipe)
        .where(Recipe.id == recipe_id)
        .options(selectinload(Recipe.ingredients).selectinload(RecipeIngredient.ingredient))
    ).first()
    if recipe is None:
        raise HTTPException(status_code=404, detail="Không tìm thấy công thức")

    items: list[RecipeIngredientRead] = []
    for ri in sorted(recipe.ingredients, key=lambda x: x.id):
        ing = ri.ingredient
        items.append(
            RecipeIngredientRead(
                ingredient_id=ri.ingredient_id,
                name=ing.name if ing else None,
                slug=ing.slug if ing else None,
                image_url=ing.image_url if ing else None,
                is_staple=ing.is_staple if ing else False,
                quantity=float(ri.quantity) if ri.quantity is not None else None,
                unit=ri.unit,
                raw_text=ri.raw_text,
            )
        )

    return RecipeDetail(
        id=recipe.id,
        title=recipe.title,
        description=recipe.description,
        image_url=recipe.image_url,
        servings=recipe.servings,
        prep_minutes=recipe.prep_minutes,
        total_kcal=recipe.total_kcal,
        protein_g=recipe.protein_g,
        carb_g=recipe.carb_g,
        fat_g=recipe.fat_g,
        steps=_lines(recipe.instructions),
        tips=_lines(recipe.tips),
        ingredients=items,
    )
