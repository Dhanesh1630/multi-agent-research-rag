
from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to Research Assistant!"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_get_documents():
    response = client.get("/documents/")
    assert response.status_code == 200


def test_research_history():
    response = client.get("/research/history")
    assert response.status_code == 200


def test_evaluation_results():
    response = client.get("/evaluation/results")
    assert response.status_code == 200
