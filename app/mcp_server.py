"""Servidor MCP: outra IA (Claude, Cursor etc.) chama o JobLens como ferramenta."""

import sys
from pathlib import Path
from typing import Annotated

from mcp.server.mcpserver import MCPServer
from pydantic import Field

from app.schemas import MAX_CHARS, AnalysisResponse
from app.services.analyzer import analyze

server = MCPServer("joblens-ai", instructions="Compara uma vaga com um perfil profissional.")
Text = Annotated[str, Field(min_length=20, max_length=MAX_CHARS)]


@server.tool()
def analisar_vaga(job_description: Text, candidate_profile: Text) -> AnalysisResponse:
    """Compara a vaga com o perfil: score, competências, lacunas e trechos usados."""
    return analyze(job_description, candidate_profile)


def client_config() -> dict:
    """Configuração pronta para colar no programa de IA, com os caminhos desta máquina."""
    root = str(Path(__file__).parents[1])
    return {
        "mcpServers": {
            "joblens-ai": {"command": sys.executable, "args": ["-m", "app.mcp_server"], "env": {"PYTHONPATH": root}}
        }
    }


if __name__ == "__main__":
    server.run("stdio")
