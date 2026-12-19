import json
from urllib.error import URLError
from urllib.request import Request, urlopen


OLLAMA_URL = "http://127.0.0.1:11434/api/generate"


def ask_local_model(job_description: str, candidate_profile: str, context: str = "", model: str = "llama3.2:1b") -> str | None:
    prompt = (
        "Você é um analisador de vagas. Responda em português, em no máximo 60 palavras. "
        "Use somente fatos escritos na VAGA e no PERFIL. Não invente tecnologias, experiências "
        "ou conhecimentos. Se algo não estiver informado, diga que não foi informado. "
        "A recomendação deve ser apenas estudar uma competência que aparece na vaga e não aparece no perfil; "
        "não sugira setores, viagens, produtos ou projetos inventados.\n\n"
        f"VAGA:\n{job_description}\n\nPERFIL:\n{candidate_profile}\n\n"
        f"CONTEXTO DOS PROJETOS DO CANDIDATO:\n{context}"
    )
    payload = json.dumps({"model": model, "prompt": prompt, "stream": False}).encode()
    try:
        request = Request(OLLAMA_URL, data=payload, headers={"Content-Type": "application/json"})
        with urlopen(request, timeout=60) as response:
            data = json.loads(response.read().decode())
        answer = data.get("response")
        return answer.strip() if isinstance(answer, str) and answer.strip() else None
    except (OSError, URLError, TimeoutError, ValueError, KeyError):
        return None
