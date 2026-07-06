"""
jd_processor.py

Processes the Job Description.
"""

from src.text_cleaner import TextCleaner
from src.extractor import ResumeExtractor


class JDProcessor:

    @staticmethod
    def process(jd_text):

        # Initialize properly (IMPORTANT FIX)
        cleaner = TextCleaner()
        extractor = ResumeExtractor()

        # Clean text
        cleaned = cleaner.clean(jd_text)

        # Extract structured info
        data = extractor.extract(cleaned)

        return {
            "text": cleaned,
            "skills": data.get("skills", []),
            "education": data.get("education", []),
            "experience": data.get("experience_years", 0)
        }