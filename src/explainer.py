"""
explainer.py

Generates candidate explanations based on scoring results.
"""

class ResumeExplainer:

    def explain_candidate(
        self,
        candidate_name,
        score_data,
        matched_skills,
        missing_skills,
        experience
    ):

        final_score = score_data["final_score"]

        if final_score >= 85:
            recommendation = "Hire Immediately"

        elif final_score >= 70:
            recommendation = "Shortlist"

        elif final_score >= 55:
            recommendation = "Consider"

        else:
            recommendation = "Reject"

        strengths = []

        if score_data["similarity_score"] >= 80:
            strengths.append("Strong semantic similarity with the Job Description.")

        if score_data["skill_score"] >= 70:
            strengths.append(
                f"Possesses {len(matched_skills)} required technical skills."
            )

        if experience >= 2:
            strengths.append(
                f"Relevant experience of {experience} years."
            )
        else:
            strengths.append(
                "Suitable for fresher/entry-level opportunities."
            )

        weaknesses = []

        if missing_skills:
            weaknesses.append(
                "Missing Skills: " + ", ".join(missing_skills)
            )

        if experience == 0:
            weaknesses.append(
                "No professional experience found."
            )

        summary = (
            f"{candidate_name} obtained an overall score of "
            f"{final_score:.2f}. "
            f"The candidate matches {len(matched_skills)} required skills "
            f"and has {experience} years of experience."
        )

        return {
            "recommendation": recommendation,
            "strengths": strengths,
            "weaknesses": weaknesses,
            "summary": summary
        }