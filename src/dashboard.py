"""
Streamlit Dashboard for Resume Screening AI Agent
"""

import streamlit as st
import pandas as pd
import os

from src.text_cleaner import TextCleaner
from src.extractor import ResumeExtractor
from src.embedder import Embedder
from src.scorer import ResumeScorer
from src.ranker import ResumeRanker
from src.explainer import ResumeExplainer
from src.exporter import ResultExporter

st.set_page_config(page_title="AI Resume Screener", layout="wide")

st.title("🚀 AI Resume Screening Dashboard")
st.markdown("Upload Job Description and Resumes for AI-powered ranking")

# ----------------------------
# FILE UPLOAD
# ----------------------------

jd_file = st.file_uploader("Upload Job Description (.txt)", type=["txt"])
resume_files = st.file_uploader(
    "Upload Resumes (.txt, .pdf, .docx)",
    type=["txt", "pdf", "docx"],
    accept_multiple_files=True
)

# ----------------------------
# PROCESS BUTTON
# ----------------------------

if st.button("🚀 Run Screening"):

    if not jd_file or not resume_files:
        st.error("Please upload JD and resumes")
        st.stop()

    os.makedirs("temp", exist_ok=True)

    # ----------------------------
    # SAVE JD
    # ----------------------------
    jd_path = os.path.join("temp", jd_file.name)
    with open(jd_path, "wb") as f:
        f.write(jd_file.read())

    jd_text = ResumeExtractor().extract_text(jd_path)

    # ----------------------------
    # PROCESS RESUMES
    # ----------------------------
    extractor = ResumeExtractor()
    cleaner = TextCleaner()
    embedder = Embedder()
    scorer = ResumeScorer()
    ranker = ResumeRanker(scorer)

    resumes = []

    for file in resume_files:

        file_path = os.path.join("temp", file.name)
        with open(file_path, "wb") as f:
            f.write(file.read())

        text = extractor.extract_text(file_path)

        resumes.append({
            "name": file.name,
            "text": text
        })

    # ----------------------------
    # JD PROCESSING
    # ----------------------------

    jd_clean = cleaner.clean(jd_text)
    jd_emb = embedder.encode(jd_clean)
    jd_skills = extractor.extract(jd_clean)["skills"]

    # ----------------------------
    # CANDIDATES
    # ----------------------------

    candidates = []

    for r in resumes:

        clean = cleaner.clean(r["text"])
        extracted = extractor.extract(clean)
        emb = embedder.encode(clean)

        candidates.append({
            "name": r["name"],
            "embedding": emb,
            "skills": extracted.get("skills", []),
            "experience": extracted.get("experience_years", 0)
        })

    # ----------------------------
    # RANKING
    # ----------------------------

    ranked = ranker.rank_candidates(
        jd_emb,
        jd_skills,
        candidates
    )

    # ----------------------------
    # AI EXPLANATION
    # ----------------------------

    explainer = ResumeExplainer()
    exporter = ResultExporter()

    final_results = []

    for r in ranked:

        explanation = explainer.explain_candidate(
            name=r["name"],
            job_description=jd_text,
            score_data=r["breakdown"],
            skills=r["skills"],
            experience=r["experience"]
        )

        final_results.append({
            "Rank": r["rank"],
            "Name": r["name"],
            "Score": r["final_score"],
            "Skills": ", ".join(r["skills"]),
            "Experience": r["experience"],
            "Explanation": explanation
        })

    # ----------------------------
    # DISPLAY RESULTS
    # ----------------------------

    st.subheader("🏆 Ranked Candidates")

    df = pd.DataFrame(final_results)
    st.dataframe(df, use_container_width=True)

    st.subheader("📊 Score Chart")
    st.bar_chart(df.set_index("Name")["Score"])

    # ----------------------------
    # EXPANDER VIEW (HR STYLE)
    # ----------------------------

    st.subheader("🧠 AI Analysis")

    for row in final_results:

        with st.expander(f"Rank {row['Rank']} - {row['Name']}"):

            st.write("**Skills:**", row["Skills"])
            st.write("**Experience:**", row["Experience"])
            st.write("**AI Explanation:**")
            st.write(row["Explanation"])

    # ----------------------------
    # EXPORT
    # ----------------------------

    csv_path = exporter.export_csv(final_results)
    json_path = exporter.export_json(final_results)

    st.success("Export completed!")

    st.download_button(
        "📥 Download CSV",
        data=open(csv_path, "rb"),
        file_name="results.csv"
    )

    st.download_button(
        "📥 Download JSON",
        data=open(json_path, "rb"),
        file_name="results.json"
    )