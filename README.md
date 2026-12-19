# 🔎 JobLens AI

> An AI-powered job analyzer that compares a job description with your professional profile, identifies skill gaps and creates a focused study plan.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![RAG](https://img.shields.io/badge/RAG-coming%20next-7C3AED?style=for-the-badge)
![License](https://img.shields.io/badge/license-MIT-22C55E?style=for-the-badge)

JobLens AI is a portfolio project focused on practical AI Engineering: structured APIs, document ingestion, retrieval-augmented generation, LLM evaluation and workflow automation with n8n.

## 🎯 Problem

Job descriptions are long, inconsistent and full of hidden requirements. Candidates need a clear answer to three questions:

1. How compatible is my profile with this role?
2. Which skills am I missing?
3. What should I study and practice next?

## ✨ MVP

- Analyze a job description against a candidate profile
- Extract technical skills from both texts
- Calculate a transparent compatibility score
- Identify matched skills and gaps
- Generate a prioritized study plan
- Expose the analysis through a documented REST API

## 🧠 AI roadmap

### Phase 1 — Working baseline

- [x] FastAPI project structure
- [x] Input validation with Pydantic
- [x] Explainable skill extraction
- [x] Compatibility scoring
- [x] Automated tests

### Phase 2 — RAG

- [ ] Ingest CV, project README files and notes
- [ ] Create embeddings
- [ ] Store vectors in Chroma or PostgreSQL/pgvector
- [ ] Retrieve evidence before generating the analysis
- [ ] Cite the source document for every recommendation

### Phase 3 — LLM and agents

- [ ] Integrate Ollama for local inference
- [ ] Add LangGraph orchestration
- [ ] Generate interview questions
- [ ] Add structured outputs and guardrails
- [ ] Evaluate answer quality with a small golden dataset

### Phase 4 — Automation

- [ ] Add n8n workflow for job intake
- [ ] Persist analyses
- [ ] Send a weekly study summary
- [ ] Add dashboard and history

## 🏗️ Architecture

```text
Job description + candidate documents
                 │
                 ▼
          FastAPI ingestion
                 │
                 ├── baseline analyzer
                 ├── embeddings + vector store (next)
                 └── LLM/agent orchestration (next)
                 │
                 ▼
       compatibility + gaps + study plan
                 │
                 ▼
             n8n workflows (next)
```

## 🚀 Run locally

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1   # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open the API documentation at `http://127.0.0.1:8000/docs`.

Run tests:

```bash
pytest
```

## 📡 Example request

```bash
curl -X POST http://127.0.0.1:8000/api/v1/analyze \
  -H "Content-Type: application/json" \
  -d @examples/analyze.json
```

## 🔐 Design principles

- Explainable results instead of an opaque score
- Local-first AI with Ollama in the roadmap
- No API keys required for the baseline
- Small components that can be tested independently
- Every AI feature must have evidence, evaluation and documentation

## 🗺️ Repository structure

```text
joblens-ai/
├── app/
│   ├── main.py              # FastAPI application
│   ├── schemas.py           # Request and response contracts
│   └── services/analyzer.py # Explainable baseline analyzer
├── examples/analyze.json
├── tests/test_analyzer.py
├── requirements.txt
└── README.md
```

## 📌 Status

🚧 MVP in development. The baseline is intentionally deterministic; RAG and local LLM capabilities will be added in small, testable iterations.

## License

MIT
