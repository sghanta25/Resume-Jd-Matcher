# Resume–Job Description Matcher using RAG + LLaMA (Local)

A semantic Resume ↔ Job Description matching system that identifies skill gaps and safely rewrites resume bullets using a **retrieval-first, decision-controlled RAG pipeline**.

Unlike naive LLM-based resume tools, this project prevents hallucination by enforcing strict retrieval and coverage rules before invoking an LLM.

---

## 🚀 Features

- 🔍 Semantic matching using **Sentence Transformers + FAISS**
- 📊 Skill gap analysis with match percentage
- 🧠 Decision layer to classify JD coverage
- ✍️ Controlled resume bullet rewriting using **LLaMA 3 (via Ollama)**
- 🛑 No hallucinated skills (LLM only refines retrieved content)
- 💻 Runs fully **locally** (no paid APIs)

---

## 🧠 System Architecture

Job Description
↓
Chunking
↓
Embedding (SentenceTransformer)
↓
FAISS Retrieval
↓
Semantic Score + Skill Check
↓
Decision Layer
├── WELL COVERED → LLaMA Rewrite
└── MISSING → Flag Skill Gap


---

## 🛠 Tech Stack

- Python
- Sentence-Transformers (`all-MiniLM-L6-v2`)
- FAISS (CPU)
- Ollama (LLaMA 3)
- NumPy, scikit-learn

---

# Project Structure

resume_jd_matcher/
├── src/
│ ├── main.py # Pipeline orchestration
│ ├── rag_generator.py # LLaMA resume refinement
│ ├── retriever.py # FAISS semantic search
│ ├── utils.py # Cleaning, chunking, skills
├── data/
│ ├── resume.txt
│ ├── job_description.txt
├── requirements.txt
├── .gitignore
└── README.md


---

## ⚙️ Setup Instructions

### 1️⃣ Clone repository
```bash
git clone https://github.com/your-username/resume-jd-matcher.git
cd resume-jd-matcher

2️⃣ Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Install & run Ollama
Download: https://ollama.com

Pull model:

ollama pull llama3
Start Ollama service:

ollama serve
▶️ Run the Project
python src/main.py
📌 Example Output
Matched Skills: {'python', 'sql', 'machine learning'}
Missing Skills: {'docker', 'java'}
Match Score: 62.5%

JD: strong experience with python and sql
→ Coverage Status: WELL COVERED
→ Rewritten Resume Bullet:
* Utilized SQL to perform data analysis and feature extraction, leveraging Python expertise.
🧩 Why This Project is Different
❌ No blind resume rewriting

❌ No LLM hallucination

✅ Retrieval-first design

✅ Decision-layer controlled generation

✅ Industry-style RAG pipeline

🔮 Future Improvements
RAG v2 with multi-hop retrieval

Cloud LLM integration (GPT-4 / Claude)

Web interface (Streamlit)

Multi-resume comparison

👤 Author

Mohd Fardeen Khan
AI / ML Engineer


---

## 4️⃣ Git commands (run exactly)

From project root:

```bash
git init
git add .
git commit -m "Initial commit: Resume–JD matcher with RAG and LLaMA"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/resume-jd-matcher.git
git push -u origin main
