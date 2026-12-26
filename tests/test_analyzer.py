from app.services.analyzer import analyze


def test_analyzer_returns_matches_gaps_and_source():
    result = analyze("Python FastAPI RAG LLM PostgreSQL Docker", "Moro em BH. Uso Python e Docker.")
    assert result.score == 33
    assert result.matched_skills == ["docker", "python"]
    assert result.missing_skills == ["fastapi", "llm", "postgresql", "rag"]
    assert [(source.number, source.text) for source in result.sources] == [(2, "Uso Python e Docker.")]


def test_job_without_known_skill_has_no_score():
    assert analyze("Vendedor externo com carro próprio", "Uso Python e Docker.").score is None
