from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
VALID = {"job_description": "Vaga para Python e Docker", "candidate_profile": "Trabalho com Python há anos."}


def test_analyze_endpoint():
    response = client.post("/api/v1/analyze", json=VALID)
    assert response.status_code == 200
    assert response.json()["score"] == 50


def test_rejects_short_and_huge_text():
    for text in ("curto", "a" * 20_001):
        assert client.post("/api/v1/analyze", json={**VALID, "job_description": text}).status_code == 422


def test_home_page_opens():
    assert "JobLens AI" in client.get("/").text
