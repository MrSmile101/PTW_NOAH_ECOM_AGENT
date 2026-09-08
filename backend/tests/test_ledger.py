from datetime import date

from app.core.ledger import FoodEntry, cumulative_deficit, summarize_day


def test_deficit_when_under_target():
    led = summarize_day(date(2026, 9, 7), 2100, [FoodEntry(kcal=800), FoodEntry(kcal=900)])
    assert led.consumed_kcal == 1700
    assert led.remaining_kcal == 400
    assert led.status == "deficit"


def test_surplus_when_over_target():
    led = summarize_day(date(2026, 9, 7), 2000, [FoodEntry(kcal=2500)])
    assert led.status == "surplus"
    assert led.remaining_kcal == -500


def test_on_target_within_band():
    led = summarize_day(date(2026, 9, 7), 2000, [FoodEntry(kcal=1980)])
    assert led.status == "on_target"


def test_macros_summed():
    led = summarize_day(
        date(2026, 9, 7),
        2000,
        [FoodEntry(kcal=500, protein_g=30, carb_g=40, fat_g=10), FoodEntry(kcal=300, protein_g=20)],
    )
    assert led.protein_g == 50
    assert led.carb_g == 40


def test_cumulative_deficit_sums_days():
    assert cumulative_deficit([300, 200, -100, 400]) == 800
