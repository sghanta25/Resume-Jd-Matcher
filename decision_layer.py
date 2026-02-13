def classify_requirement(skill_present, semantic_score):
    if skill_present:
        return "WELL COVERED"

    if semantic_score >= 0.55:
        return "WELL COVERED"
    elif semantic_score >= 0.35:
        return "PARTIALLY COVERED"
    else:
        return "MISSING"
