from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import Ingredient
from app.db.session import get_db
from app.schemas.ingredient import IngredientRead

router = APIRouter(prefix="/ingredients", tags=["ingredients"])


@router.get("", response_model=list[IngredientRead])
def list_ingredients(
    db: Session = Depends(get_db),
    category: str | None = Query(default=None),
    q: str | None = Query(default=None, description="Tìm theo tên (khớp một phần)"),
    limit: int = Query(default=200, le=500),
) -> list[Ingredient]:
    stmt = select(Ingredient).order_by(Ingredient.category, Ingredient.name).limit(limit)
    if category:
        stmt = stmt.where(Ingredient.category == category)
    if q:
        stmt = stmt.where(Ingredient.name.ilike(f"%{q}%"))
    return list(db.scalars(stmt))
