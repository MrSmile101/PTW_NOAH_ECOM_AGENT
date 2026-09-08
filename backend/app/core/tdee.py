"""Thuật toán TDEE (claude.md §5.1).

BMR: Mifflin-St Jeor. TDEE = BMR * hệ số vận động.
Mục tiêu calo/ngày theo goal, có sàn an toàn không dưới BMR.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

Sex = Literal["male", "female"]
ActivityLevel = Literal["sedentary", "light", "moderate", "active", "very_active"]
Goal = Literal["lose", "maintain", "gain"]

ACTIVITY_FACTORS: dict[ActivityLevel, float] = {
    "sedentary": 1.2,
    "light": 1.375,
    "moderate": 1.55,
    "active": 1.725,
    "very_active": 1.9,
}

# ~7700 kcal ≈ 1 kg mỡ cơ thể
KCAL_PER_KG = 7700.0


@dataclass(frozen=True)
class TdeeResult:
    bmr: float
    tdee: float
    target_kcal: float
    daily_delta: float  # âm = thâm hụt, dương = thặng dư so với TDEE


def bmr_mifflin_st_jeor(*, sex: Sex, weight_kg: float, height_cm: float, age: int) -> float:
    if weight_kg <= 0 or height_cm <= 0 or age <= 0:
        raise ValueError("weight_kg, height_cm, age phải dương")
    base = 10 * weight_kg + 6.25 * height_cm - 5 * age
    return base + (5 if sex == "male" else -161)


def tdee(bmr: float, activity_level: ActivityLevel) -> float:
    return bmr * ACTIVITY_FACTORS[activity_level]


def target_kcal(
    tdee_value: float,
    bmr: float,
    goal: Goal,
    *,
    rate_kg_per_week: float = 0.5,
) -> float:
    """Calo mục tiêu/ngày.

    lose:  TDEE - thâm hụt (theo tốc độ), nhưng không thấp hơn BMR.
    gain:  TDEE + thặng dư (theo tốc độ).
    maintain: TDEE.
    """
    if rate_kg_per_week < 0:
        raise ValueError("rate_kg_per_week không âm")
    daily_shift = rate_kg_per_week * KCAL_PER_KG / 7.0

    if goal == "maintain":
        return round(tdee_value, 1)
    if goal == "lose":
        return round(max(tdee_value - daily_shift, bmr), 1)
    return round(tdee_value + daily_shift, 1)


def compute_tdee(
    *,
    sex: Sex,
    weight_kg: float,
    height_cm: float,
    age: int,
    activity_level: ActivityLevel,
    goal: Goal = "maintain",
    rate_kg_per_week: float = 0.5,
) -> TdeeResult:
    bmr = bmr_mifflin_st_jeor(sex=sex, weight_kg=weight_kg, height_cm=height_cm, age=age)
    tdee_value = tdee(bmr, activity_level)
    target = target_kcal(tdee_value, bmr, goal, rate_kg_per_week=rate_kg_per_week)
    return TdeeResult(
        bmr=round(bmr, 1),
        tdee=round(tdee_value, 1),
        target_kcal=target,
        daily_delta=round(target - tdee_value, 1),
    )


def predicted_weight_change_kg(cumulative_deficit_kcal: float) -> float:
    """Ước lượng thay đổi cân nặng từ thâm hụt calo tích luỹ. Âm = giảm cân."""
    return round(-cumulative_deficit_kcal / KCAL_PER_KG, 3)
