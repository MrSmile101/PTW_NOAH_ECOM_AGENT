from pydantic import BaseModel, ConfigDict, Field


class IngredientMini(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    slug: str
    image_url: str | None = None


class RecipeIngredientRead(BaseModel):
    ingredient_id: int | None
    name: str | None
    slug: str | None
    image_url: str | None = None
    is_staple: bool = False
    quantity: float | None = None
    unit: str | None = None
    raw_text: str | None = None


class RecipeSummary(BaseModel):
    id: int
    title: str
    description: str | None = None
    image_url: str | None = None
    servings: int | None = None
    prep_minutes: int | None = None
    total_kcal: float | None = None


class RecipeDetail(RecipeSummary):
    protein_g: float | None = None
    carb_g: float | None = None
    fat_g: float | None = None
    steps: list[str] = Field(default_factory=list)
    tips: list[str] = Field(default_factory=list)
    ingredients: list[RecipeIngredientRead] = Field(default_factory=list)


class RecipeMatchRequest(BaseModel):
    ingredient_ids: list[int] = Field(default_factory=list)
    limit: int = Field(default=20, ge=1, le=100)
    min_coverage: float = Field(default=0.0, ge=0.0, le=1.0)


class RecipeMatch(BaseModel):
    recipe: RecipeSummary
    total: int
    matched: int
    coverage: float
    missing: list[IngredientMini] = Field(default_factory=list)
