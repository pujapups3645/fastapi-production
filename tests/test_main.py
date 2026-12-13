import sys
import os

sys.path.append(os.path.abspath("."))

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")

    assert response.status_code == 200

    data = response.json()

    assert "message" in data


def test_health():
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"


def test_generate_success():
    payload = {
        "prompt": "Explain FastAPI",
        "max_tokens": 200,
        "temperature": 0.5
    }

    response = client.post(
        "/api/v1/generate",
        json=payload
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "success"
    assert data["original_prompt"] == "Explain FastAPI"


def test_generate_error():
    payload = {
        "prompt": "error request"
    }

    response = client.post(
        "/api/v1/generate",
        json=payload
    )

    assert response.status_code == 400