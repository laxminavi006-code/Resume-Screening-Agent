"""
extractor.py

Extracts structured information from resumes and job descriptions.

Extracts:
- Name
- Email
- Phone
- Skills
- Experience
- Education
- Projects
- Certifications
"""

import re

from src.config import (
    SKILLS,
    EDUCATION_KEYWORDS
)


class ResumeExtractor:

    def __init__(self):

        self.skill_keywords = sorted(
            SKILLS,
            key=len,
            reverse=True
        )

        self.education_keywords = EDUCATION_KEYWORDS

    # ======================================================
    # MAIN
    # ======================================================

    def extract(self, text):

        if not text:

            return {
                "name": "",
                "email": "",
                "phone": "",
                "skills": [],
                "education": [],
                "experience_years": 0,
                "projects": [],
                "certifications": []
            }

        lower = text.lower()

        return {

            "name": self.extract_name(text),

            "email": self.extract_email(text),

            "phone": self.extract_phone(text),

            "skills": self.extract_skills(lower),

            "education": self.extract_education(lower),

            "experience_years": self.extract_experience(lower),

            "projects": self.extract_projects(text),

            "certifications": self.extract_certifications(text)
        }

    # ======================================================
    # NAME
    # ======================================================

    def extract_name(self, text):

        lines = [
            line.strip()
            for line in text.split("\n")
            if line.strip()
        ]

        for line in lines[:6]:

            if (
                len(line.split()) <= 4
                and "@" not in line
                and not any(ch.isdigit() for ch in line)
            ):
                return line

        return ""

    # ======================================================
    # EMAIL
    # ======================================================

    def extract_email(self, text):

        match = re.search(
            r'[\w\.-]+@[\w\.-]+\.\w+',
            text
        )

        return match.group() if match else ""

    # ======================================================
    # PHONE
    # ======================================================

    def extract_phone(self, text):

        match = re.search(
            r'(\+91[\-\s]?)?[6-9]\d{9}',
            text
        )

        return match.group() if match else ""

    # ======================================================
    # SKILLS
    # ======================================================

    def extract_skills(self, text):

        found = []

        text = " " + text + " "

        for skill in self.skill_keywords:

            if f" {skill} " in text:

                found.append(skill)

        return sorted(list(set(found)))

    # ======================================================
    # EXPERIENCE
    # ======================================================

    def extract_experience(self, text):

        patterns = [

            r'(\d+)\+?\s+years',

            r'(\d+)\+?\s+yrs',

            r'experience\s*[:\-]?\s*(\d+)',

            r'(\d+)\s+year'
        ]

        years = []

        for pattern in patterns:

            matches = re.findall(pattern, text)

            for m in matches:

                try:
                    years.append(int(m))
                except:
                    pass

        return max(years) if years else 0

    # ======================================================
    # EDUCATION
    # ======================================================

    def extract_education(self, text):

        found = []

        for edu in self.education_keywords:

            if edu in text:
                found.append(edu)

        return sorted(list(set(found)))

    # ======================================================
    # PROJECTS
    # ======================================================

    def extract_projects(self, text):

        projects = []

        lines = text.split("\n")

        capture = False

        for line in lines:

            l = line.lower()

            if "project" in l:

                capture = True
                continue

            if capture:

                if line.strip() == "":
                    break

                projects.append(line.strip())

        return projects

    # ======================================================
    # CERTIFICATIONS
    # ======================================================

    def extract_certifications(self, text):

        certs = []

        keywords = [

            "certification",
            "certificate",
            "coursera",
            "udemy",
            "nptel",
            "aws",
            "google",
            "microsoft"
        ]

        lines = text.split("\n")

        for line in lines:

            l = line.lower()

            for key in keywords:

                if key in l:

                    certs.append(line.strip())
                    break

        return certs