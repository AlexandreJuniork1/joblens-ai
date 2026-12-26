import json
from io import BytesIO

from app.services import rag
from app.services.rag import Chunk, chunk_text, retrieve


def test_chunks_are_sentences_numbered_in_order():
    chunks = chunk_text("Uso Python. Uso Node.js no trabalho.\n- Gosto de café")
    assert chunks == [Chunk(1, "Uso Python."), Chunk(2, "Uso Node.js no trabalho."), Chunk(3, "Gosto de café")]


def test_long_sentence_is_split():
    assert [chunk.text for chunk in chunk_text("um dois tres", max_words=2)] == ["um dois", "tres"]


def test_without_ollama_keeps_only_related_chunks_and_original_number():
    chunks = chunk_text("Gosto de café. Moro em BH. Uso Python.")
    assert retrieve("Vaga Python", chunks) == [Chunk(3, "Uso Python.")]


def test_embeddings_add_one_chunk_by_meaning(monkeypatch):
    vectors = {"embeddings": [[1, 0], [0, 1], [1, 0.1]]}
    monkeypatch.setattr(rag, "urlopen", lambda *a, **k: BytesIO(json.dumps(vectors).encode()))
    chunks = [Chunk(1, "Gosto de café."), Chunk(2, "Vendi carros por anos.")]
    assert retrieve("Vendedor externo", chunks) == [chunks[1]]
