from pydantic import BaseModel, ConfigDict, Field


class IngredientBase(BaseModel):
    name: str = Field(max_length=120)
    slug: str = Field(max_length=120)
    category: str = Field(max_length=32)
    aliases: list[str] = Field(default_factory=list)
    is_staple: bool = False
    image_url: str | None = None
    kcal_per_100g: float | None = None
    protein_per_100g: float | None = None
    carb_per_100g: float | None = None
    fat_per_100g: float | None = None


class IngredientCreate(IngredientBase):
    pass


class IngredientRead(IngredientBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
