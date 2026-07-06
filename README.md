# 🤖 AI Resume Screening Agent

An intelligent AI-powered Resume Screening System that automatically analyzes resumes against a Job Description (JD), ranks candidates based on relevance, generates AI-based explanations, and exports results in JSON format.

Built with **Python**, **Machine Learning**, **NLP**, and **Streamlit**.

---

## 📌 Features

* 📄 Upload a Job Description (.txt)
* 📑 Upload multiple resumes (.pdf, .docx, .txt)
* 🧹 Resume parsing and text preprocessing
* 🧠 AI-based resume analysis
* 🎯 Resume-to-JD similarity scoring
* 🏆 Automatic candidate ranking
* 💡 AI-generated explanations for each candidate
* 📊 Interactive Streamlit dashboard
* 📁 Export ranked candidates to JSON

---

## 🛠️ Tech Stack

**Programming Language**

* Python

**Libraries & Frameworks**

* Streamlit
* Scikit-learn
* Pandas
* NumPy
* pdfplumber
* python-docx
* Sentence Transformers

**Concepts Used**

* Natural Language Processing (NLP)
* Semantic Similarity
* Resume Parsing
* Text Cleaning
* Feature Extraction
* Candidate Ranking
* AI-Based Resume Screening

---

## 📂 Project Structure

```text
Resume-Screening-Agent/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── jd/
│   └── resumes/
│
├── output/
│   └── ranked_candidates.json
│
├── src/
│   ├── parser.py
│   ├── jd_processor.py
│   ├── text_cleaner.py
│   ├── extractor.py
│   ├── embedder.py
│   ├── scorer.py
│   ├── ranker.py
│   ├── explainer.py
│   └── exporter.py
│
└── assets/
    └── screenshots/
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/laxminavi006-code/Resume-Screening-Agent.git
cd Resume-Screening-Agent
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will open automatically in your browser.

---

## 🚀 How It Works

1. Upload a Job Description (.txt).
2. Upload one or more resumes.
3. The application extracts and cleans text.
4. AI analyzes resumes against the job description.
5. Candidates are scored and ranked.
6. AI generates explanations for each candidate.
7. Results are displayed and exported as JSON.

---

## 📊 Sample Output

* Ranked Candidate List
* Resume Matching Score
* AI Explanation
* JSON Export

---

## 🎯 Future Enhancements

* ATS Score Prediction
* PDF Report Generation
* CSV/Excel Export
* Skill Gap Analysis
* Interview Question Generation
* LLM-based Candidate Feedback
* Resume Recommendation Engine

---

## 📸 Screenshots

Add screenshots of the following pages:

* dashboard--> ![alt text](image.png)

* Candidate Ranking---> ![alt text](image-1.png)

* Exported Results-->![alt text](image-2.png)

* AI Explanations-->![alt text](image-3.png)

* AI Explanations-->![alt text](image-4.png)

---

## 👩‍💻 Author

**Laxmi Navi**

* LinkedIn: https://linkedin.com/in/laxmi-navi04
* GitHub: https://github.com/laxminavi006-code

---

## 📄 License

This project is intended for educational and portfolio purposes.
