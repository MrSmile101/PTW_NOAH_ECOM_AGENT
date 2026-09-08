"""Test API công thức — chạm DB thật (skip nếu không có Postgres đã seed)."""

from __future__ import annotations

import pytest
from app.db.models import Ingredient
from app.db.session import SessionLocal
from fastapi.testclient import TestClient
from sqlalchemy import select

pytestmark = pytest.mark.usefixtures("seeded")


def _ids(*slugs: str) -> list[int]:
    with SessionLocal() as db:
        rows = db.scalars(select(Ingredient).where(Ingredient.slug.in_(slugs))).all()
    return [r.id for r in rows]


def test_list_recipes_not_empty(client: TestClient):
    resp = client.get("/api/recipes")
    assert resp.status_code == 200
    assert len(resp.json()) >= 12


def test_match_returns_full_recipe_first(client: TestClient):
    # Đủ nguyên liệu cho "Rau muống xào tỏi" (rau muống + tỏi; còn lại là staple).
    resp = client.post("/api/recipes/match", json={"ingredient_ids": _ids("rau-muong", "toi")})
    assert resp.status_code == 200
    data = resp.json()
    assert data, "phải có ít nhất 1 gợi ý"
    top = data[0]
    assert top["recipe"]["title"] == "Rau muống xào tỏi"
    assert top["missing"] == []
    assert top["coverage"] == 1.0


def test_match_reports_missing_non_staple(client: TestClient):
    # Chỉ có cá lóc -> canh chua cá lóc thiếu nhiều nguyên liệu (không tính gia vị staple).
    resp = client.post(
        "/api/recipes/match",
        json={"ingredient_ids": _ids("ca-loc"), "min_coverage": 0.0},
    )
    assert resp.status_code == 200
    matches = {m["recipe"]["title"]: m for m in resp.json()}
    canh_chua = matches.get("Canh chua cá lóc")
    assert canh_chua is not None
    assert canh_chua["matched"] == 1
    missing_slugs = {m["slug"] for m in canh_chua["missing"]}
    assert "me-chua" in missing_slugs or "dua-thom" in missing_slugs
    # gia vị cơ bản không nằm trong "thiếu"
    assert "nuoc-mam" not in missing_slugs


def test_recipe_detail_has_steps_tips_ingredients(client: TestClient):
    rid = client.get("/api/recipes").json()[0]["id"]
    resp = client.get(f"/api/recipes/{rid}")
    assert resp.status_code == 200
    body = resp.json()
    assert len(body["steps"]) >= 2
    assert len(body["tips"]) >= 1
    assert len(body["ingredients"]) >= 3
    assert any(i["raw_text"] for i in body["ingredients"])


def test_recipe_detail_404(client: TestClient):
    assert client.get("/api/recipes/999999").status_code == 404


def test_ingredients_endpoint_exposes_image_url(client: TestClient):
    resp = client.get("/api/ingredients?q=cà chua")
    assert resp.status_code == 200
    rows = resp.json()
    assert rows and rows[0]["image_url"] and rows[0]["image_url"].startswith("https://")
