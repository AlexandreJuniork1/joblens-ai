from fastapi import FastAPI

from app.schemas import AnalyzeRequest, AnalysisResponse
from app.services.analyzer import analyze

app = FastAPI(title="JobLens AI", version="0.1.0", description="Explainable job analysis API")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/v1/analyze", response_model=AnalysisResponse)
def analyze_job(request: AnalyzeRequest) -> AnalysisResponse:
    return analyze(request.job_description, request.candidate_profile)
