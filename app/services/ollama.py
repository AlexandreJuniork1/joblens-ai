"""Opções comuns das chamadas ao Ollama."""

import os

BASE_URL = "http://127.0.0.1:11434"


def device_options() -> dict[str, int]:
    """Usa o processador, a menos que JOBLENS_GPU=1.

    Em placa de vídeo integrada (Vulkan) o texto saiu com sílabas repetidas; no processador, não.
    """
    return {} if os.getenv("JOBLENS_GPU") == "1" else {"num_gpu": 0}
