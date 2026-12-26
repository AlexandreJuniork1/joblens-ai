"""Compara a vaga com o perfil. O score sai de regras; a IA só explica."""

from app.schemas import AnalysisResponse, Source
from app.services.local_ai import ask_local_model
from app.services.rag import chunk_text, retrieve
from app.services.skills import find_skills, with_implied


def compare(job_description: str, candidate_profile: str) -> tuple[list[str], list[str]]:
    """Devolve as competências da vaga que o perfil tem e as que faltam."""
    required = find_skills(job_description)
    available = with_implied(find_skills(candidate_profile))
    return sorted(required & available), sorted(required - available)


def analyze(job_description: str, candidate_profile: str) -> AnalysisResponse:
    matched, missing = compare(job_description, candidate_profile)
    total = len(matched) + len(missing)
    if not total:
        # Sem requisito reconhecido não há conta a fazer: 0% daria a impressão errada.
        return AnalysisResponse(
            score=None,
            matched_skills=[],
            missing_skills=[],
            recommendations=["Não reconheci competências técnicas na vaga. Cole a lista de requisitos completa."],
        )
    recommendations = [f"Estude {skill} e adicione um exemplo prático ao seu portfólio." for skill in missing]
    if not recommendations:
        recommendations.append("Mostre no currículo um exemplo concreto de cada competência da vaga.")
    selected = retrieve(job_description, chunk_text(candidate_profile))
    context = "\n".join(f"[{chunk.number}] {chunk.text}" for chunk in selected)
    ai_analysis = ask_local_model(context, matched, missing)
    return AnalysisResponse(
        score=round(len(matched) / total * 100),
        matched_skills=matched,
        missing_skills=missing,
        recommendations=recommendations,
        ai_analysis=ai_analysis,
        analysis_source="regras locais e IA local (Ollama)" if ai_analysis else "regras locais",
        sources=[Source(number=chunk.number, text=chunk.text) for chunk in selected],
    )
