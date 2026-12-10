from fastapi.testclient import TestClient
from main import app


def test_health():
    with TestClient(app) as client:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["model_loaded"] is True


def test_predict():
    with TestClient(app) as client:
        data = {
            "rooms": 3,
            "distance": 5.0,
            "postcode": 3067,
            "landsize": 250,
            "southern_metropolitan": 1,
            "bathroom": 2,
        }
        response = client.post("/predict", json=data)
        assert response.status_code == 200
        assert response.json()["predicted_price"] > 0