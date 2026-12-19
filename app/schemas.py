from pydantic import BaseModel, Field


class AnalyzeRequest(BaseModel):
    job_description: str = Field(min_length=20)
    candidate_profile: str = Field(min_length=20)


class AnalysisResponse(BaseModel):
    score: int
    matched_skills: list[str]
    missing_skills: list[str]
    recommendations: list[str]
    ai_analysis: str | None = None
    analysis_source: str = "regras locais"
    sources: list[str] = []

