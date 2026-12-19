import re


def retrieve_context(query: str, candidate_profile: str = "", limit: int = 3) -> list[dict[str, str]]:
    if not candidate_profile.strip():
        return []
    projects = [{"name": "Perfil informado", "content": candidate_profile}]
    terms = set(re.findall(r"[a-z0-9+#.-]+", query.lower()))
    scored = []
    for project in projects:
        words = set(re.findall(r"[a-z0-9+#.-]+", project["content"].lower()))
        score = len(terms & words)
        if score:
            scored.append((score, project))
    return [project for _, project in sorted(scored, key=lambda item: item[0], reverse=True)[:limit]]
