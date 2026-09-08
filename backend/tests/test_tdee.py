import pytest
from app.core.tdee import (
    bmr_mifflin_st_jeor,
    compute_tdee,
    predicted_weight_change_kg,
    target_kcal,
    tdee,
)


def test_bmr_mifflin_male_known_value():
    # Nam 30 tuổi, 80kg, 180cm: 10*80 + 6.25*180 - 5*30 + 5 = 1780
    assert bmr_mifflin_st_jeor(sex="male", weight_kg=80, height_cm=180, age=30) == pytest.approx(
        1780
    )


def test_bmr_mifflin_female_known_value():
    # Nữ 30 tuổi, 60kg, 165cm: 600 + 1031.25 - 150 - 161 = 1320.25
    assert bmr_mifflin_st_jeor(sex="female", weight_kg=60, height_cm=165, age=30) == pytest.approx(
        1320.25
    )


def test_bmr_rejects_non_positive():
    with pytest.raises(ValueError):
        bmr_mifflin_st_jeor(sex="male", weight_kg=0, height_cm=180, age=30)


def test_tdee_applies_activity_factor():
    assert tdee(1780, "moderate") == pytest.approx(1780 * 1.55)


def test_target_lose_has_deficit_but_not_below_bmr():
    t = target_kcal(2500, bmr=1800, goal="lose", rate_kg_per_week=0.5)
    assert t < 2500
    assert t >= 1800


def test_target_lose_clamped_to_bmr_for_aggressive_rate():
    t = target_kcal(1900, bmr=1800, goal="lose", rate_kg_per_week=1.5)
    assert t == pytest.approx(1800)


def test_target_gain_adds_surplus():
    assert target_kcal(2500, bmr=1800, goal="gain", rate_kg_per_week=0.5) > 2500


def test_target_maintain_equals_tdee():
    assert target_kcal(2345.6, bmr=1800, goal="maintain") == pytest.approx(2345.6)


def test_compute_tdee_end_to_end():
    r = compute_tdee(
        sex="male",
        weight_kg=80,
        height_cm=180,
        age=30,
        activity_level="moderate",
        goal="lose",
        rate_kg_per_week=0.5,
    )
    assert r.bmr == pytest.approx(1780)
    assert r.tdee == pytest.approx(2759, abs=1)
    assert r.target_kcal < r.tdee
    assert r.daily_delta < 0


def test_predicted_weight_change_is_negative_for_deficit():
    assert predicted_weight_change_kg(7700) == pytest.approx(-1.0)
