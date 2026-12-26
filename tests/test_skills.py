import pytest

from app.services.skills import find_skills, with_implied


@pytest.mark.parametrize("text, expected", [
    ("Integrei LLMs por APIs REST e Postgres.", {"llm", "rest api", "postgresql"}),
    ("Nunca usei Docker.", set()),
    ("Não domino Redis, porém uso Python.", {"python"}),
    ("Criei fluxos no n8n.", {"n8n"}),
    ("No experience with Docker.", set()),
    ("Programo em JavaScript.", {"javascript"}),
    ("Uso C# e Node.js.", {"c#", "node.js"}),
])
def test_find_skills(text, expected):
    assert find_skills(text) == expected


def test_framework_implies_language():
    assert with_implied({"fastapi"}) == {"fastapi", "python"}
