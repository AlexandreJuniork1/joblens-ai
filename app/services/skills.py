"""Reconhece competências técnicas em textos em português e inglês."""

import re

# Nome mostrado na tela -> formas de escrever que contam como a mesma competência.
SKILLS: dict[str, tuple[str, ...]] = {
    "python": ("python",),
    "fastapi": ("fastapi", "fast api"),
    "django": ("django",),
    "flask": ("flask",),
    "php": ("php",),
    "laravel": ("laravel",),
    "java": ("java",),
    "spring": ("spring", "spring boot"),
    "c#": ("c#", "csharp"),
    "rust": ("rust",),
    "javascript": ("javascript",),
    "typescript": ("typescript",),
    "node.js": ("node.js", "nodejs", "node"),
    "react": ("react", "react.js", "reactjs"),
    "vue.js": ("vue.js", "vuejs", "vue"),
    "sql": ("sql",),
    "postgresql": ("postgresql", "postgres"),
    "mysql": ("mysql",),
    "mongodb": ("mongodb", "mongo"),
    "redis": ("redis",),
    "kafka": ("kafka",),
    "docker": ("docker",),
    "kubernetes": ("kubernetes", "k8s"),
    "terraform": ("terraform",),
    "linux": ("linux",),
    "git": ("git",),
    "ci/cd": ("ci/cd", "integração contínua", "continuous integration"),
    "aws": ("aws", "amazon web services"),
    "azure": ("azure",),
    "gcp": ("gcp", "google cloud"),
    "rest api": ("rest api", "rest apis", "api rest", "apis rest", "integrações rest"),
    "machine learning": ("machine learning", "aprendizado de máquina"),
    "pytorch": ("pytorch",),
    "scikit-learn": ("scikit-learn", "sklearn"),
    "pandas": ("pandas",),
    "airflow": ("airflow",),
    "spark": ("spark", "pyspark"),
    "llm": ("llm", "llms", "modelos de linguagem", "modelo de linguagem", "large language models"),
    "rag": ("rag", "retrieval augmented generation", "retrieval-augmented generation"),
    "embeddings": ("embeddings", "embedding"),
    "pgvector": ("pgvector",),
    "chroma": ("chroma", "chromadb"),
    "langchain": ("langchain",),
    "langgraph": ("langgraph",),
    "llamaindex": ("llamaindex", "llama index"),
    "agents": ("agents", "agentes", "ai agents", "agentes de ia"),
    "mcp": ("mcp", "model context protocol"),
    "fine-tuning": ("fine-tuning", "fine tuning", "ajuste fino"),
    "prompt engineering": ("prompt engineering", "engenharia de prompt", "engenharia de prompts"),
    "evaluation": ("evaluation", "avaliação de llms", "avaliação de modelos", "llm evaluation"),
    "observability": ("observability", "observabilidade"),
    "n8n": ("n8n",),
}

# Quem tem a competência da esquerda também tem as da direita.
IMPLIES: dict[str, tuple[str, ...]] = {
    "fastapi": ("python",),
    "django": ("python",),
    "flask": ("python",),
    "laravel": ("php",),
    "postgresql": ("sql",),
    "mysql": ("sql",),
}

_PATTERNS = {
    skill: re.compile(r"(?<![\w+#])(?:" + "|".join(re.escape(alias) for alias in aliases) + r")(?![\w+#])")
    for skill, aliases in SKILLS.items()
}
_CLAUSES = re.compile(r"[.!?;:](?=\s|$)|\n|\b(?:mas|porém|contudo|but|however)\b")
# "no" sozinho fica de fora: em português é preposição ("fluxos no n8n").
_NEGATION = re.compile(
    r"\b(?:não|nunca|sem|falta|jamais|not|never|without|no (?:prior |previous )?(?:experience|knowledge))\b|n't\b"
)


def find_skills(text: str) -> set[str]:
    """Devolve as competências afirmadas no texto; "nunca usei Docker" não conta."""
    found: set[str] = set()
    for clause in _CLAUSES.split(re.sub(r"[ \t]+", " ", text.lower())):
        negation = _NEGATION.search(clause)
        affirmed = clause[: negation.start()] if negation else clause
        found |= {skill for skill, pattern in _PATTERNS.items() if pattern.search(affirmed)}
    return found


def with_implied(skills: set[str]) -> set[str]:
    """Acrescenta as competências que vêm junto (quem usa FastAPI sabe Python)."""
    return skills | {implied for skill in skills for implied in IMPLIES.get(skill, ())}


def mentioned_skills(text: str) -> set[str]:
    """Devolve tudo que foi citado, mesmo negado. Serve para conferir a resposta da IA."""
    lowered = re.sub(r"\s+", " ", text.lower())
    return {skill for skill, pattern in _PATTERNS.items() if pattern.search(lowered)}
