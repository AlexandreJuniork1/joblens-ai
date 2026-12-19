import json
import math
import re
from urllib.request import Request, urlopen


EMBED_URL = "http://127.0.0.1:11434/api/embed"


def chunk_text(text: str, size: int = 500) -> list[str]:
    words = text.split()
    return [" ".join(words[i:i + size]) for i in range(0, len(words), size)] or [text]


def _cosine(left: list[float], right: list[float]) -> float:
    dot = sum(a * b for a, b in zip(left, right))
    norm_left = math.sqrt(sum(a * a for a in left))
    norm_right = math.sqrt(sum(b * b for b in right))
    return dot / (norm_left * norm_right) if norm_left and norm_right else 0.0


def embed(text: str, model: str = "nomic-embed-text") -> list[float] | None:
    try:
        body = json.dumps({"model": model, "input": text}).encode()
        request = Request(EMBED_URL, data=body, headers={"Content-Type": "application/json"})
        with urlopen(request, timeout=30) as response:
            data = json.loads(response.read().decode())
        return data.get("embeddings", [None])[0]
    except (OSError, ValueError, KeyError, TypeError):
        return None


def retrieve(query: str, documents: list[str], limit: int = 3) -> list[str]:
    query_vector = embed(query)
    if not query_vector:
        terms = set(re.findall(r"[a-z0-9+#.-]+", query.lower()))
        return sorted(documents, key=lambda doc: len(terms & set(doc.lower().split())), reverse=True)[:limit]
    scored = []
    for document in documents:
        vector = embed(document)
        if vector:
            scored.append((_cosine(query_vector, vector), document))
    return [document for _, document in sorted(scored, reverse=True)[:limit]]
