def skill_gap(jd_skills, resume_skills):
    matched = jd_skills & resume_skills
    missing = jd_skills - resume_skills
    score = round(len(matched) / len(jd_skills) * 100, 2)
    return matched, missing, score
