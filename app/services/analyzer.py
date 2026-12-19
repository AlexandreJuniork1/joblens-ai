import re

from app.schemas import AnalysisResponse
from app.services.local_ai import ask_local_model
from app.services.rag import chunk_text, retrieve


SKILLS = (
    "python", "fastapi", "rag", "llm", "langchain", "langgraph", "llamaindex",
    "n8n", "postgresql", "pgvector", "chroma", "docker", "aws", "azure",
    "gcp", "sql", "typescript", "javascript", "machine learning", "agents",
    "embeddings", "evaluation", "observability", "mcp", "rest api",
)


def _skills(text: str) -> set[str]:
    normalized = re.sub(r"\s+", " ", text.lower())
    return {
        skill for skill in SKILLS
        if re.search(rf"(?<![a-z0-9]){re.escape(skill)}(?![a-z0-9])", normalized)
    }


def analyze(job_description: str, candidate_profile: str) -> AnalysisResponse:
    required = _skills(job_description)
    available = _skills(candidate_profile)
    matched = sorted(required & available)
    missing = sorted(required - available)
    score = round((len(matched) / len(required)) * 100) if required else 0
    recommendations = [
        f"Estude {skill} e adicione um exemplo prático ao seu portfólio."
        for skill in missing
    ]
    if not recommendations:
        recommendations.append("Crie testes, documentação e uma demonstração do projeto.")
    chunks = chunk_text(candidate_profile)
    selected = retrieve(job_description, chunks)
    context = "\n".join(f"- Trecho do perfil: {item}" for item in selected)
    ai_analysis = ask_local_model(job_description, candidate_profile, context)
    return AnalysisResponse(
        score=score,
        matched_skills=matched,
        missing_skills=missing,
        recommendations=recommendations,
        ai_analysis=ai_analysis,
        analysis_source="IA local (Ollama)" if ai_analysis else "regras locais",
        sources=[f"trecho {index + 1} do perfil informado" for index, _ in enumerate(selected)],
    )
