import streamlit as st
import pandas as pd
import subprocess
from pathlib import Path

st.set_page_config(
    page_title="AI Resume Screening Agent",
    page_icon="📄",
    layout="wide"
)

st.title("🤖 AI Resume Screening Agent")

st.write(
    """
Upload your resumes into **data/resumes/**
and your Job Description into **data/jd/**

Then click **Run Screening**.
"""
)

if st.button("🚀 Run Resume Screening"):

    with st.spinner("Running AI Agent..."):

        result = subprocess.run(
            ["python", "app.py"],
            capture_output=True,
            text=True
        )

    if result.returncode == 0:

        st.success("Resume Screening Completed Successfully!")

        csv_file = Path("output/ranking.csv")

        if csv_file.exists():

            df = pd.read_csv(csv_file)

            st.subheader("🏆 Ranked Candidates")

            st.dataframe(df, use_container_width=True)

            st.bar_chart(df.set_index("name")["final_score"])

        else:

            st.warning("ranking.csv not found.")

    else:

        st.error(result.stderr)