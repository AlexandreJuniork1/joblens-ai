from pydantic import BaseModel, Field

MAX_CHARS = 20_000


class AnalyzeRequest(BaseModel):
    job_description: str = Field(min_length=20, max_length=MAX_CHARS)
    candidate_profile: str = Field(min_length=20, max_length=MAX_CHARS)


class Source(BaseModel):
    """Trecho do perfil usado na análise, com a posição dele no texto original."""

    number: int
    text: str


class AnalysisResponse(BaseModel):
    score: int | None
    matched_skills: list[str]
    missing_skills: list[str]
    recommendations: list[str]
    ai_analysis: str | None = None
    analysis_source: str = "regras locais"
    sources: list[Source] = []
