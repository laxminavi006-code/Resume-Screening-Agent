"""
Streamlit Dashboard for Resume Screening AI Agent
"""

import os
import tempfile

import pandas as pd
import streamlit as st

from src.parser import ResumeParser
from src.text_cleaner import TextCleaner
from src.extractor import ResumeExtractor
from src.embedder import Embedder
from src.scorer import ResumeScorer
from src.ranker import ResumeRanker
from src.explainer import ResumeExplainer
from src.exporter import ResultExporter

# -----------------------------
# Page Config
# -----------------------------

st.set_page_config(page_title="AI Resume Screener", layout="wide")
st.title("🚀 AI Resume Screening Dashboard")

# -----------------------------
# Cache model (important)
# -----------------------------

@st.cache_resource
def load_embedder():
    return Embedder()

# -----------------------------
# File Upload Section
# -----------------------------

st.sidebar.header("📂 Upload Files")

jd_file = st.sidebar.file_uploader(
    "Upload Job Description (txt)",
    type=["txt"]
)

resume_files = st.sidebar.file_uploader(
    "Upload Resumes (PDF/TXT/DOCX)",
    type=["pdf", "txt", "docx"],
    accept_multiple_files=True
)

# -----------------------------
# Run Button
# -----------------------------

if st.button("🚀 Run Screening"):

    if not jd_file or not resume_files:
        st.error("Please upload JD and at least 1 resume")
        st.stop()

    st.info("Starting Resume Screening Pipeline...")

    # -------------------------
    # Save uploaded files
    # -------------------------

    temp_dir = tempfile.mkdtemp()

    jd_path = os.path.join(temp_dir, jd_file.name)

    with open(jd_path, "wb") as f:
        f.write(jd_file.read())

    resume_paths = []

    for file in resume_files:
        path = os.path.join(temp_dir, file.name)

        with open(path, "wb") as f:
            f.write(file.read())

        resume_paths.append(path)

    # -------------------------
    # Initialize modules
    # -------------------------

    parser = ResumeParser()
    cleaner = TextCleaner()
    extractor = ResumeExtractor()
    embedder = load_embedder()
    scorer = ResumeScorer()
    ranker = ResumeRanker(scorer)
    explainer = ResumeExplainer()
    exporter = ResultExporter()

    # -------------------------
    # Load JD
    # -------------------------

    with open(jd_path, "r", encoding="utf-8") as f:
        jd_text = f.read()

    st.write("📄 JD Loaded")

    # -------------------------
    # Load Resumes
    # -------------------------

    resume_data = parser.load_files(resume_paths)

    st.write(f"📄 Resumes Loaded: {len(resume_data)}")

    # -------------------------
    # Process JD
    # -------------------------

    jd_clean = cleaner.clean(jd_text)
    jd_embedding = embedder.encode(jd_clean)
    jd_extracted = extractor.extract(jd_clean)
    jd_skills = jd_extracted.get("skills", [])

    # -------------------------
    # Process Candidates
    # -------------------------

    candidates = []

    for resume in resume_data:

        clean_text = cleaner.clean(resume["text"])
        extracted = extractor.extract(clean_text)
        embedding = embedder.encode(clean_text)

        candidates.append(
            {
                "name": extracted.get("name") or resume["name"],
                "resume_text": clean_text,
                "embedding": embedding,
                "skills": extracted.get("skills", []),
                "experience": extracted.get("experience_years", 0),
                "education": extracted.get("education", []),
                "projects": extracted.get("projects", []),
                "certifications": extracted.get("certifications", []),
            }
        )

    # -------------------------
    # Ranking
    # -------------------------

    ranked = ranker.rank_candidates(
        jd_embedding=jd_embedding,
        jd_skills=jd_skills,
        candidates=candidates,
    )

    st.success("🏆 Ranking Completed")

    # -------------------------
    # AI Explanations
    # -------------------------

    final_output = []

    for c in ranked:

        score_data = {
            "final_score": c["final_score"],
            "similarity_score": c["similarity_score"],
            "skill_score": c["skill_score"],
            "experience_score": c["experience_score"],
        }

        explanation = explainer.explain_candidate(
            candidate_name=c["name"],
            score_data=score_data,
            matched_skills=c["matched_skills"],
            missing_skills=c["missing_skills"],
            experience=c["experience"],
        )

        c["ai_explanation"] = explanation
        final_output.append(c)

    # -------------------------
    # Results Table
    # -------------------------

    st.subheader("🏆 Ranked Candidates")

    df = pd.DataFrame(
        [
            {
                "Rank": c["rank"],
                "Candidate": c["name"],
                "Score": c["final_score"],
                "Similarity": c["similarity_score"],
                "Skill Match": c["skill_score"],
                "Experience": c["experience"],
                "Matched Skills": ", ".join(c["matched_skills"]),
                "Missing Skills": ", ".join(c["missing_skills"]),
            }
            for c in final_output
        ]
    )

    st.dataframe(df, use_container_width=True)

    st.bar_chart(df.set_index("Candidate")["Score"])

    # -------------------------
    # Expandable explanations
    # -------------------------

    st.subheader("🧠 AI Explanations")

    for c in final_output:

        with st.expander(f"{c['name']} - Score: {c['final_score']}"):

            exp = c["ai_explanation"]

            st.success(exp["recommendation"])

            st.write("### Strengths")

            for s in exp["strengths"]:
                st.write("✔", s)

            st.write("### Weaknesses")

            for w in exp["weaknesses"]:
                st.write("✖", w)

            st.write("### Summary")
            st.write(exp["summary"])

    # -------------------------
    # Export results
    # -------------------------

    csv_path = exporter.export_csv(final_output)
    json_path = exporter.export_json(final_output)

    with open(csv_path, "rb") as f:
        st.download_button(
            "📥 Download CSV",
            f,
            file_name="ranked_resumes.csv",
        )

    st.info(f"JSON saved at: {json_path}")

    st.success("🎯 Screening Completed Successfully!")