from typing import Literal

from pydantic import BaseModel, Field


class TdeeRequest(BaseModel):
    sex: Literal["male", "female"]
    age: int = Field(gt=0, lt=120)
    height_cm: float = Field(gt=0, lt=260)
    weight_kg: float = Field(gt=0, lt=400)
    activity_level: Literal["sedentary", "light", "moderate", "active", "very_active"]
    goal: Literal["lose", "maintain", "gain"] = "maintain"
    rate_kg_per_week: float = Field(default=0.5, ge=0, le=1.5)


class TdeeResponse(BaseModel):
    bmr: float
    tdee: float
    target_kcal: float
    daily_delta: float
