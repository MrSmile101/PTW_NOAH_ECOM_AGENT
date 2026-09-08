"""Sổ calo theo ngày (claude.md §5.1).

remaining = target - tổng kcal đã log trong ngày.
Trạng thái: deficit nếu tổng < target, surplus nếu >, on_target nếu bằng (trong biên).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Literal

LedgerStatus = Literal["deficit", "on_target", "surplus"]
ON_TARGET_BAND_KCAL = 50.0


@dataclass(frozen=True)
class FoodEntry:
    kcal: float
    protein_g: float = 0.0
    carb_g: float = 0.0
    fat_g: float = 0.0


@dataclass(frozen=True)
class DailyLedger:
    day: date
    target_kcal: float
    consumed_kcal: float
    remaining_kcal: float
    status: LedgerStatus
    protein_g: float
    carb_g: float
    fat_g: float


def summarize_day(day: date, target: float, entries: list[FoodEntry]) -> DailyLedger:
    consumed = sum(e.kcal for e in entries)
    remaining = target - consumed

    if remaining > ON_TARGET_BAND_KCAL:
        status: LedgerStatus = "deficit"
    elif remaining < -ON_TARGET_BAND_KCAL:
        status = "surplus"
    else:
        status = "on_target"

    return DailyLedger(
        day=day,
        target_kcal=round(target, 1),
        consumed_kcal=round(consumed, 1),
        remaining_kcal=round(remaining, 1),
        status=status,
        protein_g=round(sum(e.protein_g for e in entries), 1),
        carb_g=round(sum(e.carb_g for e in entries), 1),
        fat_g=round(sum(e.fat_g for e in entries), 1),
    )


def cumulative_deficit(daily_remaining: list[float]) -> float:
    """Tổng thâm hụt tích luỹ (dương = tổng thâm hụt) qua nhiều ngày."""
    return round(sum(daily_remaining), 1)
