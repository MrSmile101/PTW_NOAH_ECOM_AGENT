from fastapi import APIRouter

from app.api.routes import health, ingredients, recipes, tdee

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(ingredients.router)
api_router.include_router(recipes.router)
api_router.include_router(tdee.router)
