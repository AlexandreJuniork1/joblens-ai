from app.services.analyzer import analyze


def test_analyzer_returns_matches_and_gaps():
    result = analyze(
        "Python FastAPI RAG LLM PostgreSQL Docker",
        "Python Docker SQL backend",
    )
    assert result.score == 33
    assert result.matched_skills == ["docker", "python"]
    assert result.missing_skills == ["fastapi", "llm", "postgresql", "rag"]

