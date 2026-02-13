import re

from preprocessing import clean_text
from skill_extraction import extract_skills
from normalization import normalize_skills
from gap_analysis import skill_gap

from faiss_index import FaissRetriever
from decision_layer import classify_requirement
from rag_generator import refine_resume_with_llm




SKILLS = [
    "python", "machine learning", "nlp",
    "pytorch", "tensorflow", "sql", "docker", "java", "javascript"
]


def load_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def chunk_text(text):
    # one meaningful sentence per chunk
    sentences = re.split(r"\n|-|\.", text)
    return [s.strip() for s in sentences if len(s.strip()) > 15]


def main():
    # -------- Load data --------
    jd_text = load_text("data/job_description.txt")
    resume_text = load_text("data/resume.txt")

    # -------- Clean text --------
    jd_clean = clean_text(jd_text)
    resume_clean = clean_text(resume_text)

    # -------- Skill extraction --------
    jd_skills = normalize_skills(extract_skills(jd_clean, SKILLS))
    resume_skills = normalize_skills(extract_skills(resume_clean, SKILLS))

    matched, missing, score = skill_gap(jd_skills, resume_skills)

    print("\n📌 Skill Match Summary")
    print("Matched Skills:", matched)
    print("Missing Skills:", missing)
    print(f"Match Score: {score:.2f}%")

    # -------- Chunking --------
    resume_chunks = chunk_text(resume_clean)
    jd_chunks = chunk_text(jd_clean)

    # -------- FAISS Retrieval --------
    retriever = FaissRetriever()
    retriever.build_index(resume_chunks)

    print("\n🔍 Resume ↔ JD Coverage Analysis\n")

    for jd_line in jd_chunks:
        if jd_line.startswith("we are hiring") or jd_line.startswith("requirements"):
            continue

        results = retriever.search(jd_line, top_k=1)
        best_match = results[0]

        semantic_score = best_match["score"]

        # Check skill overlap correctly
        skill_present = any(
            skill in jd_line
            for skill in resume_skills
        )

        decision = classify_requirement(skill_present, semantic_score)

        print(f"JD: {jd_line}")
        print(f"→ Resume Match: {best_match['text']}")
        print(f"→ Semantic Score: {semantic_score:.3f}")
        print(f"→ Coverage Status: {decision}")

        # -------- LLaMA refinement (RAG + LLM) --------
        if decision == "WELL COVERED":
            rewritten = refine_resume_with_llm(
                jd_line,
                best_match["text"]
            )
            print("→ Rewritten Resume Bullet:")
            print(rewritten)

        print("-" * 60)


if __name__ == "__main__":
    main()
