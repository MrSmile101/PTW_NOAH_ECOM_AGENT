from app.core.matching import RecipeForMatch, rank_recipes, score_recipe


def _recipe(rid, ings, staples=(), prep=None):
    return RecipeForMatch(
        recipe_id=rid,
        title=f"Món {rid}",
        ingredient_ids=frozenset(ings),
        staple_ingredient_ids=frozenset(staples),
        prep_minutes=prep,
    )


def test_full_match_has_no_missing():
    r = score_recipe(_recipe(1, {1, 2, 3}), frozenset({1, 2, 3}))
    assert r.matched == 3
    assert r.missing_ids == []
    assert r.coverage == 1.0


def test_staples_not_counted_as_missing():
    # Thiếu nguyên liệu 9 nhưng đó là gia vị cơ bản -> không tính thiếu.
    r = score_recipe(_recipe(1, {1, 2, 9}, staples={9}), frozenset({1, 2}))
    assert r.missing_ids == []


def test_missing_non_staple_is_reported():
    r = score_recipe(_recipe(1, {1, 2, 5}, staples={9}), frozenset({1, 2}))
    assert r.missing_ids == [5]


def test_empty_recipe_scored_worst():
    r = score_recipe(_recipe(1, set()), frozenset({1}))
    assert r.score == float("-inf")


def test_ranking_prefers_higher_coverage():
    recipes = [
        _recipe(1, {1, 2, 3, 4}),  # có 2/4
        _recipe(2, {1, 2}),  # có 2/2
    ]
    ranked = rank_recipes(recipes, frozenset({1, 2}), limit=10)
    assert ranked[0].recipe_id == 2


def test_ranking_respects_min_coverage_filter():
    recipes = [_recipe(1, {1, 2, 3, 4})]
    assert rank_recipes(recipes, frozenset({1}), min_coverage=0.5) == []


def test_ranking_penalises_long_prep_time():
    fast = _recipe(1, {1, 2}, prep=10)
    slow = _recipe(2, {1, 2}, prep=120)
    ranked = rank_recipes([slow, fast], frozenset({1, 2}), limit=10)
    assert ranked[0].recipe_id == 1
