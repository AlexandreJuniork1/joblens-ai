from app.services.rag import chunk_text, retrieve


def test_chunk_text_splits_long_profile():
    assert chunk_text("um dois tres quatro", size=2) == ["um dois", "tres quatro"]


def test_retrieve_falls_back_to_keyword_search_without_embeddings():
    assert retrieve("python", ["Experiência com Python", "Experiência com Vue"], 1) == ["Experiência com Python"]
