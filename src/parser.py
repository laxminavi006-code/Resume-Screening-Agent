"""
parser.py

Parses resumes and Job Descriptions.

Supported Formats:
- PDF
- DOCX
- TXT
"""

from pathlib import Path
import pdfplumber
from docx import Document

from src.config import (
    SUPPORTED_RESUME_TYPES,
    SUPPORTED_JD_TYPES
)


class ResumeParser:

    # ---------------------------------------------------
    # Parse Single File
    # ---------------------------------------------------

    @staticmethod
    def parse_resume(file_path):

        file_path = Path(file_path)

        if not file_path.exists():
            raise FileNotFoundError(
                f"{file_path} does not exist."
            )

        suffix = file_path.suffix.lower()

        if suffix == ".pdf":
            return ResumeParser._read_pdf(file_path)

        elif suffix == ".docx":
            return ResumeParser._read_docx(file_path)

        elif suffix == ".txt":
            return ResumeParser._read_txt(file_path)

        raise ValueError(
            f"Unsupported file format: {suffix}"
        )

    # ---------------------------------------------------
    # PDF
    # ---------------------------------------------------

    @staticmethod
    def _read_pdf(file_path):

        text = []

        with pdfplumber.open(file_path) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text.append(page_text)

        return "\n".join(text)

    # ---------------------------------------------------
    # DOCX
    # ---------------------------------------------------

    @staticmethod
    def _read_docx(file_path):

        doc = Document(file_path)

        text = []

        for para in doc.paragraphs:

            if para.text.strip():

                text.append(para.text)

        return "\n".join(text)

    # ---------------------------------------------------
    # TXT
    # ---------------------------------------------------

    @staticmethod
    def _read_txt(file_path):

        return Path(file_path).read_text(
            encoding="utf-8",
            errors="ignore"
        )

    # ---------------------------------------------------
    # Load Multiple Resumes
    # ---------------------------------------------------

    @staticmethod
    def load_files(file_paths):

        resumes = []

        for path in file_paths:

            try:

                text = ResumeParser.parse_resume(path)

                resumes.append({
                    "name": Path(path).name,
                    "filepath": str(path),
                    "text": text
                })

            except Exception as e:

                print(f"Error loading {path}: {e}")

        return resumes

    # ---------------------------------------------------
    # Parse Job Description
    # ---------------------------------------------------

    @staticmethod
    def parse_jd(file_path):

        file_path = Path(file_path)

        if file_path.suffix.lower() not in SUPPORTED_JD_TYPES:

            raise ValueError(
                "JD must be PDF or TXT."
            )

        return ResumeParser.parse_resume(file_path)