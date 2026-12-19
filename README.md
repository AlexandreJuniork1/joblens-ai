# 🔎 JobLens AI

> Analisador de vagas com IA local que compara uma descrição de vaga com o perfil profissional, identifica lacunas e sugere próximos passos.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-IA%20local-111827?style=for-the-badge)
![RAG](https://img.shields.io/badge/RAG-próxima%20fase-7C3AED?style=for-the-badge)
![License](https://img.shields.io/badge/licença-MIT-22C55E?style=for-the-badge)

O JobLens AI é um projeto de portfólio focado em Engenharia de IA prática: API estruturada, análise explicável, inferência local com Ollama, RAG, avaliação de LLMs e automações com n8n.

## 🎯 Problema

Descrições de vagas são longas, inconsistentes e cheias de requisitos escondidos. A pessoa candidata precisa de respostas claras para três perguntas:

1. Qual é a compatibilidade do meu perfil com essa vaga?
2. Quais competências ainda faltam?
3. O que devo estudar e praticar agora?

## ✨ O que já funciona

- Análise de uma vaga contra um perfil profissional.
- Extração de competências técnicas dos dois textos.
- Score de compatibilidade transparente.
- Lista de competências encontradas e ausentes.
- Recomendações de estudo.
- Interface web em português.
- API REST documentada com FastAPI.
- IA local opcional com Ollama.
- RAG local com divisão em trechos, embeddings e busca por similaridade.
- Modelo de embeddings `nomic-embed-text` via Ollama.
- Contexto recuperado enviado para a LLM antes da resposta.
- Fallback automático para regras locais quando a IA não estiver disponível.
- Testes automatizados.

## 🧠 Roadmap de IA

### Fase 1 — Base funcionando

- [x] Estrutura do projeto FastAPI.
- [x] Validação de entrada com Pydantic.
- [x] Extração explicável de competências.
- [x] Score de compatibilidade.
- [x] Interface web em português.
- [x] Testes automatizados.

### Fase 2 — RAG local

- [x] Dividir o perfil em trechos.
- [x] Criar embeddings locais.
- [x] Buscar contexto por similaridade.
- [x] Enviar o contexto para a LLM local.
- [x] Informar os trechos usados na análise.
- [ ] Persistir vetores com PostgreSQL/pgvector.

### Fase 3 — LLM e agentes

- [x] Integrar Ollama para inferência local.
- [ ] Adicionar orquestração com LangGraph.
- [ ] Gerar perguntas de entrevista.
- [ ] Adicionar respostas estruturadas e proteções.
- [ ] Avaliar qualidade com um conjunto de exemplos.

### Fase 4 — Automação

- [ ] Criar fluxo n8n para receber vagas.
- [ ] Salvar análises.
- [ ] Enviar resumo semanal de estudos.
- [ ] Adicionar painel e histórico.

## 🏗️ Arquitetura atual

```text
Descrição da vaga + perfil profissional
                 ↓
            API FastAPI
                 ↓
       Trechos + embeddings locais
                 ↓
       Busca por similaridade
                 ↓
       Ollama local, se disponível
                 ↓
 Score + competências + recomendações + análise da IA
```

O projeto funciona sem conta, sem chave de API e sem serviço pago. O RAG usa `nomic-embed-text` e o modelo de análise usa `llama3.2:1b`, ambos rodando localmente pelo Ollama.

## 🚀 Rodar localmente

```bash
python -m venv .venv
./.venv/Scripts/Activate.ps1   # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Para usar a IA local, instale o Ollama e baixe o modelo configurado:

```bash
ollama pull llama3.2:1b
ollama pull nomic-embed-text
```

Abra no navegador em `http://127.0.0.1:8000`.

Documentação da API: `http://127.0.0.1:8000/docs`.

Rodar testes:

```bash
pytest
```

## 📡 Exemplo de requisição

```bash
curl -X POST http://127.0.0.1:8000/api/v1/analyze \
  -H "Content-Type: application/json" \
  -d @examples/analyze.json
```

## 🔐 Princípios do projeto

- Resultado explicável em vez de score misterioso.
- IA local como padrão para manter custo em R$ 0.
- Nenhuma chave de API obrigatória.
- Fallback seguro quando o Ollama estiver desligado.
- Componentes pequenos e testáveis.
- Toda funcionalidade de IA precisa de evidência, teste e documentação.
- Código interno segue convenções profissionais em inglês; textos para a pessoa usuária ficam em português.

## 🗺️ Estrutura do repositório

```text
joblens-ai/
├── app/
│   ├── main.py                  # Aplicação FastAPI
│   ├── schemas.py               # Contratos de entrada e saída
│   ├── services/analyzer.py     # Analisador explicável
│   ├── services/local_ai.py     # Cliente opcional do Ollama
│   └── web/                     # Interface web em português
├── docs/                        # Decisões, planos e documentação
├── examples/analyze.json        # Exemplo de requisição
├── tests/                       # Testes automatizados
├── requirements.txt
└── README.md
```

## 📌 Status

🚧 MVP em desenvolvimento. A base determinística, a IA local e o RAG com embeddings já funcionam. O próximo passo é persistir os vetores com PostgreSQL/pgvector.

## Licença

MIT
