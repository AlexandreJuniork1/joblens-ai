<h1 align="center">JobLens AI</h1>

<p align="center"><b>Cole a vaga e o seu perfil. Veja o que você já tem, o que falta e de onde saiu cada resposta.</b></p>

<p align="center">
  <img alt="Testes" src="https://github.com/AlexandreJuniork1/joblens-ai/actions/workflows/testes.yml/badge.svg">
  <img alt="Python 3.11 ou mais novo" src="https://img.shields.io/badge/Python-3.11%2B-3776AB">
  <img alt="Licença MIT" src="https://img.shields.io/badge/licença-MIT-22C55E">
</p>

## O problema

Descrição de vaga é longa e cheia de requisito escondido. O JobLens responde três perguntas:

1. Quanto o meu perfil combina com esta vaga?
2. O que ainda falta?
3. O que estudar primeiro?

Tudo roda no seu computador, de graça e sem chave de API. Seus textos não saem dele.

## Como usar

Você precisa do [Python](https://www.python.org/downloads/) 3.11 ou mais novo.

1. [Baixe o projeto](https://github.com/AlexandreJuniork1/joblens-ai/archive/refs/heads/main.zip) e extraia a pasta.
2. Abra o terminal dentro dela e instale:

   ```bash
   pip install -r requirements.txt
   ```

3. Ligue o JobLens. A tela abre sozinha no navegador:

   ```bash
   python -m app
   ```

### Ligar a IA local (opcional)

Sem ela, o score, as competências e as lacunas funcionam igual. Com ela, você ganha uma explicação em texto e uma busca melhor.

Instale o [Ollama](https://ollama.com/download) e baixe os modelos:

```bash
ollama pull llama3.2:1b
ollama pull nomic-embed-text
```

A IA roda no processador e pode demorar alguns segundos. Se você tem uma placa de vídeo dedicada, defina a variável `JOBLENS_GPU=1`.

### Usar dentro de outra IA (MCP)

O JobLens é também um servidor [MCP](https://modelcontextprotocol.io). Na tela, clique em **Conectar via MCP**, copie a configuração e cole no seu programa de IA (Claude, Cursor e outros). Ele ganha a ferramenta `analisar_vaga`.

## Como funciona

```text
vaga + perfil
   ├─ regras: competências, sinônimos e negação ("nunca usei Docker") ─► score
   └─ perfil dividido em frases ─► busca de até 4 trechos úteis ─► IA local explica
                                                                        └─► conferência ─► tela
```

- **O score não vem da IA.** Vem de regras que dá para ler em [`skills.py`](app/services/skills.py).
- **A IA recebe só os trechos encontrados,** não o perfil inteiro.
- **Cada trecho citado mostra o texto e a posição original.**
- **A resposta da IA é descartada se citar tecnologia conhecida pelas regras que não está na vaga nem no perfil, ou se contradisser as regras.**

## Resultados medidos

São 30 casos com gabarito, em português e inglês, em [`evals/casos.json`](evals/casos.json).

| O que foi medido | Primeira versão | Versão atual |
|---|---|---|
| Acerto nas competências (F1) | 50% | **98%** |
| Casos 100% corretos | 3 de 30 | **28 de 30** |

| Busca de trechos | Trechos úteis encontrados | Parte do perfil enviada à IA |
|---|---|---|
| Sem Ollama | 95% | 38% |
| Com embeddings | 100% | 57% |

Na explicação em texto, a IA local respondeu 29 casos. A conferência barrou 8 e entregou 21. Quando uma resposta é barrada, a tela mostra só o resultado das regras.

**Leia com cuidado:** os casos são fictícios, curtos e escritos por quem fez o projeto. A medição apontou erros nas regras, na busca e na conferência, que foram corrigidos, e os números acima são de depois das correções. Eles mostram evolução, não garantem o mesmo acerto em qualquer currículo.

Para repetir a medição:

```bash
pip install -r requirements-dev.txt
python -m evals.run        # sem IA
python -m evals.run --ia   # com o Ollama ligado
```

## Limites conhecidos

- Só reconhece as competências da lista em [`skills.py`](app/services/skills.py).
- Não entende competência descrita sem o nome. "Acompanho logs e métricas" não conta como observabilidade.
- "Estou estudando RAG" conta como ter RAG.
- A conferência olha só as tecnologias citadas. O modelo é pequeno e ainda pode escrever frases vagas ou fora do assunto.

## Para desenvolvedores

Python, FastAPI, Pydantic, Ollama e o SDK oficial de MCP. Testes com pytest e análise com ruff, rodando no GitHub Actions a cada envio, junto com a avaliação sem IA.

```bash
ruff check .
pytest
```

## Licença

[MIT](LICENSE)
