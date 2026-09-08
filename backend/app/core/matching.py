"""Thuật toán ghép món từ nguyên liệu có sẵn (claude.md §5.2).

Gia vị cơ bản (is_staple: muối, nước mắm, dầu ăn…) coi như luôn có -> loại khỏi phép tính.
Với mỗi công thức, xét tập "cốt lõi" = nguyên liệu công thức trừ gia vị cơ bản:
  total    = số nguyên liệu cốt lõi
  matched  = |cốt lõi ∩ pantry|
  missing  = cốt lõi \\ pantry   (danh sách cần mua thêm)
  coverage = matched / total     (1.0 = đủ đồ)
  score    = w1*coverage - w2*|missing| - w3*prep_norm
Trả về top N đã xếp hạng.
"""

from __future__ import annotations

from dataclasses import dataclass, field

# Trọng số mặc định — chỉnh theo phản hồi người dùng sau.
W_COVERAGE = 1.0
W_MISSING = 0.15
W_PREP = 0.1
PREP_NORM_MINUTES = 60.0  # mốc chuẩn hoá thời gian nấu


@dataclass(frozen=True)
class RecipeForMatch:
    recipe_id: int
    title: str
    ingredient_ids: frozenset[int]
    staple_ingredient_ids: frozenset[int] = frozenset()
    prep_minutes: int | None = None


@dataclass
class MatchResult:
    recipe_id: int
    title: str
    total: int
    matched: int
    missing_ids: list[int] = field(default_factory=list)
    coverage: float = 0.0
    score: float = 0.0


def score_recipe(recipe: RecipeForMatch, pantry_ids: frozenset[int]) -> MatchResult:
    if len(recipe.ingredient_ids) == 0:
        return MatchResult(recipe.recipe_id, recipe.title, 0, 0, [], 0.0, float("-inf"))

    # Gia vị cơ bản (muối, nước mắm, dầu ăn…) coi như "luôn có sẵn" -> bỏ khỏi phép tính.
    core_ids = recipe.ingredient_ids - recipe.staple_ingredient_ids
    total = len(core_ids)
    prep_norm = (recipe.prep_minutes or 0) / PREP_NORM_MINUTES

    if total == 0:
        # Công thức chỉ gồm gia vị cơ bản -> luôn nấu được.
        return MatchResult(
            recipe_id=recipe.recipe_id,
            title=recipe.title,
            total=0,
            matched=0,
            missing_ids=[],
            coverage=1.0,
            score=round(W_COVERAGE - W_PREP * prep_norm, 4),
        )

    matched_ids = core_ids & pantry_ids
    missing_ids = core_ids - pantry_ids
    coverage = len(matched_ids) / total

    score = W_COVERAGE * coverage - W_MISSING * len(missing_ids) - W_PREP * prep_norm

    return MatchResult(
        recipe_id=recipe.recipe_id,
        title=recipe.title,
        total=total,
        matched=len(matched_ids),
        missing_ids=sorted(missing_ids),
        coverage=round(coverage, 3),
        score=round(score, 4),
    )


def rank_recipes(
    recipes: list[RecipeForMatch],
    pantry_ids: frozenset[int],
    *,
    limit: int = 20,
    min_coverage: float = 0.0,
) -> list[MatchResult]:
    results = [score_recipe(r, pantry_ids) for r in recipes]
    results = [r for r in results if r.total > 0 and r.coverage >= min_coverage]
    results.sort(key=lambda r: (-r.score, len(r.missing_ids), -r.matched))
    return results[:limit]
