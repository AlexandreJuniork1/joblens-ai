from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.mcp_server import client_config
from app.schemas import AnalysisResponse, AnalyzeRequest
from app.services.analyzer import analyze

app = FastAPI(title="JobLens AI", version="0.2.0", description="Analisador explicável de vagas com IA")
WEB_DIR = Path(__file__).parent / "web"
app.mount("/web", StaticFiles(directory=WEB_DIR), name="web")


@app.get("/", include_in_schema=False)
def home() -> FileResponse:
    return FileResponse(WEB_DIR / "index.html")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/v1/mcp-config")
def mcp_config() -> dict:
    return client_config()


@app.post("/api/v1/analyze", response_model=AnalysisResponse)
def analyze_job(request: AnalyzeRequest) -> AnalysisResponse:
    return analyze(request.job_description, request.candidate_profile)
