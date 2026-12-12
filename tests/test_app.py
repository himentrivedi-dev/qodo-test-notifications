from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["service"] == "notifications"

def test_accepts_notification():
    response = client.post("/notifications", json={
        "customer_id": "cust-1", "event": "payment_succeeded", "reference": "pay-1"
    })
    assert response.status_code == 200
    assert response.json()["accepted"] is True
