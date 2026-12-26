import pytest


@pytest.fixture(autouse=True)
def sem_ollama(monkeypatch):
    """Os testes não dependem do Ollama: toda chamada falha, como se estivesse desligado."""
    def unavailable(*args, **kwargs):
        raise OSError("Ollama desligado nos testes")

    monkeypatch.setattr("app.services.rag.urlopen", unavailable)
    monkeypatch.setattr("app.services.local_ai.urlopen", unavailable)
