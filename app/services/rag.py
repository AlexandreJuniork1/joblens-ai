"""Busca no perfil os trechos que ajudam a responder sobre a vaga."""

import json
import math
import re
from dataclasses import dataclass
from urllib.request import Request, urlopen

from app.services.ollama import BASE_URL, device_options
from app.services.skills import find_skills, with_implied

EMBED_URL = f"{BASE_URL}/api/embed"
EMBED_MODEL = "nomic-embed-text"
MAX_WORDS = 60
TOP_K = 4


@dataclass(frozen=True)
class Chunk:
    """Trecho do perfil. `number` é a posição no texto original e serve de citação."""

    number: int
    text: str


def chunk_text(text: str, max_words: int = MAX_WORDS) -> list[Chunk]:
    """Separa o texto por frase ou linha; frase muito longa é cortada em partes."""
    pieces: list[str] = []
    for sentence in re.split(r"\n+|(?<=[.!?;])\s+", text):
        words = sentence.strip(" \t\r-•*").split()
        pieces += [" ".join(words[i:i + max_words]) for i in range(0, len(words), max_words)]
    return [Chunk(number, piece) for number, piece in enumerate(pieces, start=1)]


def _cosine(left: list[float], right: list[float]) -> float:
    dot = sum(a * b for a, b in zip(left, right, strict=True))
    norm_left = math.sqrt(sum(a * a for a in left))
    norm_right = math.sqrt(sum(b * b for b in right))
    return dot / (norm_left * norm_right) if norm_left and norm_right else 0.0


def embed(texts: list[str]) -> list[list[float]] | None:
    """Gera os vetores em uma só chamada. Devolve None se o Ollama não responder."""
    try:
        body = json.dumps({"model": EMBED_MODEL, "input": texts, "options": device_options()}).encode()
        request = Request(EMBED_URL, data=body, headers={"Content-Type": "application/json"})
        with urlopen(request, timeout=30) as response:
            vectors = json.loads(response.read().decode())["embeddings"]
        return vectors if len(vectors) == len(texts) else None
    except (OSError, ValueError, KeyError, TypeError):
        return None


def retrieve(query: str, chunks: list[Chunk], limit: int = TOP_K) -> list[Chunk]:
    """Escolhe os trechos com competência em comum com a vaga.

    Com o Ollama, o significado desempata e traz mais um trecho que as regras não reconheceram.
    """
    if not chunks:
        return []
    wanted = with_implied(find_skills(query))
    shared = {chunk.number: len(wanted & with_implied(find_skills(chunk.text))) for chunk in chunks}
    # O modelo nomic-embed-text foi treinado com estes prefixos.
    vectors = embed([f"search_query: {query}"] + [f"search_document: {chunk.text}" for chunk in chunks])
    related = [chunk for chunk in chunks if shared[chunk.number]]
    if vectors is None:
        return sorted(related, key=lambda chunk: -shared[chunk.number])[:limit]
    meaning = {
        chunk.number: _cosine(vectors[0], vector)
        for chunk, vector in zip(chunks, vectors[1:], strict=True)
    }
    related.sort(key=lambda chunk: (-shared[chunk.number], -meaning[chunk.number]))
    others = sorted((c for c in chunks if not shared[c.number]), key=lambda c: -meaning[c.number])
    return (related + others[:1])[:limit]
