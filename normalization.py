import re

SKILL_MAP = {
    "ml": "machine learning",
    "machine-learning": "machine learning",
    "python3": "python",
}

def normalize_skills(skills):
    normalized = set()

    for skill in skills:
        s = skill.lower()
        s = re.sub(r"[^a-z0-9\s\-]", "", s).strip()
        normalized.add(SKILL_MAP.get(s, s))

    return normalized
