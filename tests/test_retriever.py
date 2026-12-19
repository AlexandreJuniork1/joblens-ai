from app.services.retriever import retrieve_context


def test_retriever_returns_project_context_for_matching_job():
    results = retrieve_context("vaga com Python, FastAPI e RAG", "Tenho experiência com Python e RAG")

    assert results
    assert results[0]["name"] == "Perfil informado"
    assert "RAG" in results[0]["content"]
