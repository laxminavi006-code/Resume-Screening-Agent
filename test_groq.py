from src.ai_analyzer import AIAnalyzer

ai = AIAnalyzer()

result = ai.analyze_candidate(
    job_description="Looking for a Python developer with SQL and Machine Learning.",
    resume_text="Python SQL Machine Learning Git GitHub",
    final_score=90,
    matched_skills=["Python", "SQL", "Machine Learning"],
    missing_skills=["Docker"],
    experience=2
)

print(result)