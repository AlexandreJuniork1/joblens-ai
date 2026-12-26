"""Mede o JobLens nos 30 casos com gabarito de casos.json.

python -m evals.run        regras e busca sem IA (usado no GitHub Actions)
python -m evals.run --ia   inclui embeddings e a resposta da IA local (precisa do Ollama)
"""

import argparse
import json
import re
import sys
from pathlib import Path
from unittest.mock import patch

from app.services import local_ai, rag
from app.services.analyzer import compare

CASES = json.loads((Path(__file__).parent / "casos.json").read_text(encoding="utf-8"))
MIN_F1 = 0.90
MIN_RECALL = 0.85

# Regras da primeira versão, congeladas para servir de comparação.
OLD_SKILLS = (
    "python", "fastapi", "rag", "llm", "langchain", "langgraph", "llamaindex",
    "n8n", "postgresql", "pgvector", "chroma", "docker", "aws", "azure",
    "gcp", "sql", "typescript", "javascript", "machine learning", "agents",
    "embeddings", "evaluation", "observability", "mcp", "rest api",
)


def old_compare(job: str, profile: str) -> tuple[list[str], list[str]]:
    def skills(text: str) -> set[str]:
        return {s for s in OLD_SKILLS if re.search(rf"(?<![a-z0-9]){re.escape(s)}(?![a-z0-9])", text.lower())}
    return sorted(skills(job) & skills(profile)), sorted(skills(job) - skills(profile))


def score_skills(function) -> tuple[float, float, float, int]:
    """Precisão, cobertura e F1 de "tem" e "falta" juntos, e casos 100% certos."""
    hits = predicted = expected = exact = 0
    for case in CASES:
        matched, missing = function(case["vaga"], " ".join(case["perfil"]))
        got = {("tem", s) for s in matched} | {("falta", s) for s in missing}
        want = {("tem", s) for s in case["tem"]} | {("falta", s) for s in case["falta"]}
        hits, predicted, expected = hits + len(got & want), predicted + len(got), expected + len(want)
        exact += got == want
        if function is compare and got != want:
            print(f"  caso {case['id']}: diferença {sorted(got ^ want)}")
    precision, recall = hits / predicted, hits / expected
    return precision, recall, 2 * precision * recall / (precision + recall), exact


def score_retrieval() -> tuple[float, float]:
    """Cobertura dos trechos relevantes e parte do perfil enviada à IA."""
    found = relevant = sent = total = 0
    for case in CASES:
        chunks = [rag.Chunk(i, text) for i, text in enumerate(case["perfil"], start=1)]
        selected = {chunk.number for chunk in rag.retrieve(case["vaga"], chunks)}
        found += len(selected & set(case["relevantes"]))
        relevant += len(case["relevantes"])
        sent += len(selected)
        total += len(chunks)
    return found / relevant, sent / total


def score_answers() -> tuple[int, int, int]:
    """Respostas recebidas, barradas e entregues depois da conferência."""
    received = rejected = 0
    for case in CASES:
        matched, missing = compare(case["vaga"], " ".join(case["perfil"]))
        if not matched and not missing:
            continue
        chunks = [rag.Chunk(i, text) for i, text in enumerate(case["perfil"], start=1)]
        context = "\n".join(f"[{c.number}] {c.text}" for c in rag.retrieve(case["vaga"], chunks))
        answer = local_ai.generate(local_ai.build_prompt(context, matched, missing))
        if answer:
            received += 1
            accepted = local_ai.is_acceptable(answer, context, matched, missing)
            rejected += not accepted
            print(f"  [{case['id']}] {'' if accepted else 'BARRADA '}{answer}")
    return received, rejected, received - rejected


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ia", action="store_true")
    use_ai = parser.parse_args().ia
    if use_ai and rag.embed(["teste"]) is None:
        print("O Ollama não respondeu. Ligue-o e baixe os modelos do README.")
        return 1

    print(f"{len(CASES)} casos")
    for name, function in (("versão antiga", old_compare), ("versão atual", compare)):
        precision, recall, f1, exact = score_skills(function)
        print(f"competências, {name}: precisão {precision:.0%}, cobertura {recall:.0%}, F1 {f1:.0%}, exatos {exact}")

    with patch("app.services.rag.embed", return_value=None):
        coverage, sent = score_retrieval()
    print(f"busca sem IA: achou {coverage:.0%} dos trechos relevantes enviando {sent:.0%} do perfil")
    if use_ai:
        ai_coverage, ai_sent = score_retrieval()
        print(f"busca com embeddings: achou {ai_coverage:.0%} dos trechos relevantes enviando {ai_sent:.0%} do perfil")
        received, rejected, delivered = score_answers()
        print(f"respostas da IA: {received} recebidas, {rejected} barradas na conferência, {delivered} entregues")

    ok = f1 >= MIN_F1 and coverage >= MIN_RECALL
    print("APROVADO" if ok else f"REPROVADO: mínimo F1 {MIN_F1:.0%} e busca {MIN_RECALL:.0%}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
