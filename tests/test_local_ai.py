from unittest.mock import patch

from app.services.local_ai import ask_local_model


def test_local_model_returns_none_when_ollama_is_unavailable():
    with patch("app.services.local_ai.urlopen", side_effect=OSError):
        assert ask_local_model("vaga com python", "perfil com python") is None
