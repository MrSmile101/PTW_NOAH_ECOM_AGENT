from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_health_ok():
    resp = client.get("/api/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


def test_root_ok():
    resp = client.get("/")
    assert resp.status_code == 200


def test_tdee_endpoint():
    resp = client.post(
        "/api/tdee",
        json={
            "sex": "male",
            "age": 30,
            "height_cm": 180,
            "weight_kg": 80,
            "activity_level": "moderate",
            "goal": "lose",
        },
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["bmr"] == 1780
    assert body["target_kcal"] < body["tdee"]
