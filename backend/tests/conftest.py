"""Fixtures dùng chung.

Test logic thuần (tdee, matching, ledger, normalizer, seed_data) không cần DB.
Test API chạm DB dùng fixture `seeded` — tự bỏ qua (skip) nếu không kết nối được Postgres
hoặc bảng chưa migrate, để CI không có DB vẫn xanh phần còn lại.
"""

from __future__ import annotations

import pytest
from app.db.session import SessionLocal, engine
from app.main import app
from fastapi.testclient import TestClient
from sqlalchemy import text


@pytest.fixture(scope="session")
def _db_ready() -> None:
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1 FROM ingredients LIMIT 1"))
    except Exception as exc:  # noqa: BLE001
        pytest.skip(f"Bỏ qua test cần DB: {exc}")


@pytest.fixture(scope="session")
def seeded(_db_ready: None) -> bool:
    from scripts.seed_ingredients import seed as seed_ingredients
    from scripts.seed_recipes import seed as seed_recipes

    with SessionLocal() as db:
        seed_ingredients(db)
        seed_recipes(db)
    return True


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)
