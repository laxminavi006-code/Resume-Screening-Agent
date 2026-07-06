"""
text_cleaner.py

Text preprocessing module.

Performs:
- Lowercasing
- Remove URLs
- Remove emails
- Remove HTML tags
- Remove special characters
- Remove extra whitespace
- Preserve technical keywords
"""

import re


class TextCleaner:

    @staticmethod
    def clean(text: str) -> str:
        """
        Cleans resume/JD text.
        """

        if not text:
            return ""

        # Lowercase
        text = text.lower()

        # Remove HTML tags
        text = re.sub(r"<.*?>", " ", text)

        # Remove URLs
        text = re.sub(r"http\S+|www\S+", " ", text)

        # Remove Email IDs
        text = re.sub(
            r"[\w\.-]+@[\w\.-]+\.\w+",
            " ",
            text
        )

        # Remove Phone Numbers
        text = re.sub(
            r"(\+?\d[\d\-\s]{8,}\d)",
            " ",
            text
        )

        # Preserve programming symbols
        text = text.replace("c++", "cplusplus")
        text = text.replace("c#", "csharp")
        text = text.replace(".net", "dotnet")

        # Remove unwanted punctuation
        text = re.sub(
            r"[^a-zA-Z0-9\s]",
            " ",
            text
        )

        # Restore programming names
        text = text.replace("cplusplus", "c++")
        text = text.replace("csharp", "c#")
        text = text.replace("dotnet", ".net")

        # Remove multiple spaces
        text = re.sub(
            r"\s+",
            " ",
            text
        )

        return text.strip()

    @staticmethod
    def normalize_skills(skills):
        """
        Removes duplicate skills while preserving order.
        """

        unique = []

        for skill in skills:

            skill = skill.strip().lower()

            if skill and skill not in unique:
                unique.append(skill)

        return unique