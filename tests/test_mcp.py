import asyncio

from mcp import Client, StdioServerParameters

from app.mcp_server import client_config


def test_copied_config_starts_a_real_mcp_server():
    """Usa a mesma configuração que a tela mostra, em um processo separado."""
    config = client_config()["mcpServers"]["joblens-ai"]

    async def run():
        async with Client(StdioServerParameters(**config)) as client:
            tools = [tool.name for tool in (await client.list_tools()).tools]
            result = await client.call_tool("analisar_vaga", {
                "job_description": "Vaga para Python e Docker",
                "candidate_profile": "Trabalho com Python há anos.",
            })
            return tools, result

    tools, result = asyncio.run(run())
    assert tools == ["analisar_vaga"]
    assert result.structured_content["score"] == 50
