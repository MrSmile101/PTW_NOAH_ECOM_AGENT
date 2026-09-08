from fastapi import APIRouter

from app.core.tdee import compute_tdee
from app.schemas.tdee import TdeeRequest, TdeeResponse

router = APIRouter(prefix="/tdee", tags=["tdee"])


@router.post("", response_model=TdeeResponse)
def calculate_tdee(payload: TdeeRequest) -> TdeeResponse:
    result = compute_tdee(
        sex=payload.sex,
        weight_kg=payload.weight_kg,
        height_cm=payload.height_cm,
        age=payload.age,
        activity_level=payload.activity_level,
        goal=payload.goal,
        rate_kg_per_week=payload.rate_kg_per_week,
    )
    return TdeeResponse(
        bmr=result.bmr,
        tdee=result.tdee,
        target_kcal=result.target_kcal,
        daily_delta=result.daily_delta,
    )
