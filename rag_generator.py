import ollama

def refine_resume_with_llm(jd_requirement, resume_text):
    prompt = f"""
You are an assistant helping to improve a resume.

JOB REQUIREMENT:
{jd_requirement}

RESUME CONTENT:
{resume_text}

RULES (VERY IMPORTANT):
- Do NOT add new skills or tools
- Do NOT invent experience
- Rewrite ONLY using the resume content
- Keep it concise and professional
- One bullet point only

Rewrite the resume bullet:
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"].strip()
