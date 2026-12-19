from app.services.analyzer import analyze
from unittest.mock import patch


def test_analyzer_returns_matches_and_gaps():
    with patch("app.services.analyzer.ask_local_model", return_value=None):
        result = analyze(
            "Python FastAPI RAG LLM PostgreSQL Docker",
            "Python Docker SQL backend",
        )
    assert result.score == 33
    assert result.matched_skills == ["docker", "python"]
    assert result.missing_skills == ["fastapi", "llm", "postgresql", "rag"]

