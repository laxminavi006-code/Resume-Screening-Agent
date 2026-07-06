"""
ai_analyzer.py

Uses Groq LLM to analyze candidates after scoring.
"""

import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


class AIAnalyzer:

    def __init__(self):

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError(
                "GROQ_API_KEY not found in .env"
            )

        self.client = Groq(api_key=api_key)

    def analyze_candidate(
        self,
        job_description,
        resume_text,
        score_data,
        matched_skills,
        missing_skills,
        experience
    ):

        prompt = f"""
You are an expert HR recruiter.

Job Description

{job_description}

--------------------------------------

Candidate Resume

{resume_text}

--------------------------------------

Candidate Score

Final Score : {score_data['final_score']}

Semantic Similarity : {score_data['similarity_score']}

Skill Match : {score_data['skill_score']}

Experience Score : {score_data['experience_score']}

Matched Skills

{', '.join(matched_skills)}

Missing Skills

{', '.join(missing_skills)}

Experience

{experience} Years

--------------------------------------

Return ONLY in the following format.

Recommendation:
(Hire Immediately / Shortlist / Consider / Reject)

Strengths:
- point
- point

Weaknesses:
- point
- point

Summary:
2-3 sentences.
"""

        response = self.client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0.3

        )

        return response.choices[0].message.content