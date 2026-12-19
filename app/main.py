from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.schemas import AnalyzeRequest, AnalysisResponse
from app.services.analyzer import analyze

app = FastAPI(title="JobLens AI", version="0.1.0", description="Analisador explicável de vagas com IA")
WEB_DIR = Path(__file__).parent / "web"
app.mount("/web", StaticFiles(directory=WEB_DIR), name="web")


@app.get("/", include_in_schema=False)
def home() -> FileResponse:
    return FileResponse(WEB_DIR / "index.html")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/v1/analyze", response_model=AnalysisResponse)
def analyze_job(request: AnalyzeRequest) -> AnalysisResponse:
    return analyze(request.job_description, request.candidate_profile)
