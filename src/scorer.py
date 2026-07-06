"""
scorer.py

Calculates candidate score using

1. Semantic Similarity
2. Skill Match
3. Experience

Returns detailed score breakdown.
"""

from sklearn.metrics.pairwise import cosine_similarity

from src.config import (
    SEMANTIC_WEIGHT,
    SKILL_WEIGHT,
    EXPERIENCE_WEIGHT
)


class ResumeScorer:

    # =====================================================
    # Semantic Similarity
    # =====================================================

    @staticmethod
    def semantic_similarity(jd_embedding, resume_embedding):

        similarity = cosine_similarity(
            [jd_embedding],
            [resume_embedding]
        )[0][0]

        return max(0.0, float(similarity))

    # =====================================================
    # Skill Match
    # =====================================================

    @staticmethod
    def skill_match(jd_skills, resume_skills):

        jd = set(skill.lower() for skill in jd_skills)
        resume = set(skill.lower() for skill in resume_skills)

        matched = sorted(jd.intersection(resume))
        missing = sorted(jd - resume)

        if len(jd) == 0:
            score = 1.0
        else:
            score = len(matched) / len(jd)

        return score, matched, missing

    # =====================================================
    # Experience Score
    # =====================================================

    @staticmethod
    def experience_score(years):

        if years >= 5:
            return 1.0

        elif years >= 3:
            return 0.8

        elif years >= 2:
            return 0.6

        elif years >= 1:
            return 0.4

        else:
            # Fresher
            return 0.2

    # =====================================================
    # Final Score
    # =====================================================

    @staticmethod
    def calculate_final_score(
        semantic,
        skill,
        experience
    ):

        score = (

            semantic * SEMANTIC_WEIGHT +

            skill * SKILL_WEIGHT +

            experience * EXPERIENCE_WEIGHT

        )

        return round(score * 100, 2)

    # =====================================================
    # MAIN
    # =====================================================

    def score(

        self,

        jd_embedding,

        resume_embedding,

        jd_skills,

        resume_skills,

        experience_years

    ):

        semantic = self.semantic_similarity(
            jd_embedding,
            resume_embedding
        )

        skill_score, matched, missing = self.skill_match(
            jd_skills,
            resume_skills
        )

        experience = self.experience_score(
            experience_years
        )

        final = self.calculate_final_score(
            semantic,
            skill_score,
            experience
        )

        return {

            "final_score": final,

            "similarity_score": round(
                semantic * 100,
                2
            ),

            "skill_score": round(
                skill_score * 100,
                2
            ),

            "experience_score": round(
                experience * 100,
                2
            ),

            "matched_skills": matched,

            "missing_skills": missing

        }