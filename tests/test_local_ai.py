import json
from io import BytesIO

import pytest

from app.services import local_ai


def reply(monkeypatch, response):
    body = json.dumps({"response": response}).encode()
    monkeypatch.setattr(local_ai, "urlopen", lambda *a, **k: BytesIO(body))


def test_returns_none_when_ollama_is_off():
    assert local_ai.ask_local_model("[1] Uso Python.", ["python"], []) is None


def test_accepts_answer_based_on_context(monkeypatch):
    reply(monkeypatch, '{"resumo": "Você já usa Python."}')
    assert local_ai.ask_local_model("[1] Uso Python.", ["python"], []) == "Você já usa Python."


def test_rejects_invented_technology(monkeypatch):
    reply(monkeypatch, '{"resumo": "Você domina Kubernetes."}')
    assert local_ai.ask_local_model("[1] Uso Python.", ["python"], []) is None


@pytest.mark.parametrize("answer", [
    "Você já trabalha bem com Docker.",
    "Para esta vaga falta aprender Python.",
])
def test_rejects_answer_that_contradicts_the_rules(monkeypatch, answer):
    reply(monkeypatch, json.dumps({"resumo": answer}))
    assert local_ai.ask_local_model("[1] Uso Python.", ["python"], ["docker"]) is None


def test_accepts_missing_skill_described_as_missing(monkeypatch):
    reply(monkeypatch, '{"resumo": "Você usa Python, mas falta Docker."}')
    assert local_ai.ask_local_model("[1] Uso Python.", ["python"], ["docker"])


WRONG = ["texto solto", "[]", '{"resumo": 3}', '{"resumo": " "}', '{"resumo": "{a: b, c: d, e: f}"}']


@pytest.mark.parametrize("response", WRONG)
def test_rejects_wrong_format(monkeypatch, response):
    reply(monkeypatch, response)
    assert local_ai.ask_local_model("", ["python"], []) is None
