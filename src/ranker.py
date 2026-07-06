"""
ranker.py

Ranks multiple resumes against a Job Description.

Workflow:
1. Score every candidate
2. Store detailed breakdown
3. Sort by Final Score
4. Assign Rank
"""

from typing import List, Dict


class ResumeRanker:

    def __init__(self, scorer):
        self.scorer = scorer

    # =========================================================
    # Rank Candidates
    # =========================================================

    def rank_candidates(
        self,
        jd_embedding,
        jd_skills: List[str],
        candidates: List[Dict]
    ):

        ranked_results = []

        for candidate in candidates:

            score = self.scorer.score(
                jd_embedding=jd_embedding,
                resume_embedding=candidate["embedding"],
                jd_skills=jd_skills,
                resume_skills=candidate["skills"],
                experience_years=candidate["experience"]
            )

            ranked_results.append({

                "name": candidate["name"],

                "final_score": score["final_score"],

                "similarity_score": score["similarity_score"],

                "skill_score": score["skill_score"],

                "experience_score": score["experience_score"],

                "matched_skills": score["matched_skills"],

                "missing_skills": score["missing_skills"],

                "skills": candidate["skills"],

                "experience": candidate["experience"],

                "education": candidate.get("education", []),

                "projects": candidate.get("projects", []),

                "certifications": candidate.get("certifications", [])

            })

        # =====================================================
        # Sort Candidates
        # =====================================================

        ranked_results.sort(
            key=lambda x: x["final_score"],
            reverse=True
        )

        # =====================================================
        # Assign Rank
        # =====================================================

        for idx, candidate in enumerate(ranked_results, start=1):

            candidate["rank"] = idx

        return ranked_results

    # =========================================================
    # Top Candidate
    # =========================================================

    @staticmethod
    def top_candidate(ranked_results):

        if not ranked_results:
            return None

        return ranked_results[0]

    # =========================================================
    # Top N
    # =========================================================

    @staticmethod
    def top_n(ranked_results, n=5):

        return ranked_results[:n]