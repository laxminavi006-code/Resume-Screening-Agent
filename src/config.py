"""
config.py

Central configuration for Resume Screening AI Agent.
"""

from pathlib import Path

# ==========================================================
# PROJECT PATHS
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
JD_DIR = DATA_DIR / "jd"
RESUME_DIR = DATA_DIR / "resumes"

OUTPUT_DIR = BASE_DIR / "output"
TEMP_DIR = BASE_DIR / "temp"

JD_DIR.mkdir(parents=True, exist_ok=True)
RESUME_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
TEMP_DIR.mkdir(parents=True, exist_ok=True)

# ==========================================================
# MODEL
# ==========================================================

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# ==========================================================
# SCORING WEIGHTS
# ==========================================================

SEMANTIC_WEIGHT = 0.60
SKILL_WEIGHT = 0.25
EXPERIENCE_WEIGHT = 0.15

# ==========================================================
# SUPPORTED FILES
# ==========================================================

SUPPORTED_RESUME_TYPES = [
    ".pdf",
    ".docx",
    ".txt"
]

SUPPORTED_JD_TYPES = [
    ".pdf",
    ".txt"
]

# ==========================================================
# SKILL DATABASE
# ==========================================================

SKILLS = {

    # Languages
    "python",
    "java",
    "c",
    "c++",
    "sql",
    "mysql",
    "html",
    "css",
    "javascript",

    # AI / ML
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "nlp",
    "computer vision",

    # Libraries
    "numpy",
    "pandas",
    "matplotlib",
    "seaborn",
    "scikit learn",
    "tensorflow",
    "keras",
    "pytorch",
    "xgboost",

    # LLM
    "llm",
    "transformers",
    "huggingface",
    "langchain",
    "faiss",
    "pinecone",
    "chromadb",
    "ollama",

    # Backend
    "flask",
    "django",
    "fastapi",
    "streamlit",
    "rest api",

    # DevOps
    "docker",
    "kubernetes",
    "aws",
    "linux",
    "git",
    "github",

    # Analytics
    "excel",
    "power bi",
    "tableau"
}

# ==========================================================
# EDUCATION
# ==========================================================

EDUCATION_KEYWORDS = [

    "b.tech",
    "btech",
    "b.e",
    "be",
    "bca",
    "mca",
    "m.tech",
    "mtech",
    "bsc",
    "msc",
    "master",
    "bachelor",
    "phd"
]

# ==========================================================
# EXPORT
# ==========================================================

CSV_OUTPUT = OUTPUT_DIR / "ranked_candidates.csv"
JSON_OUTPUT = OUTPUT_DIR / "ranked_candidates.json"
PDF_OUTPUT = OUTPUT_DIR / "resume_screening_report.pdf"