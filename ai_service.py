
import pandas as pd

from resume_service import process_resume
from matching_engine import match_opportunity


def get_recommendations(resume_file):

    # STEP 1: Process the uploaded resume
    result = process_resume(resume_file)

    # STEP 2: Extract skills
    student_skills = []

    for category, skills in result["skills"]["by_category"].items():
        student_skills.extend(skills)

    # STEP 3: Load internship data
    opportunities = pd.read_csv("opportunities.csv")

    results = []

    # STEP 4: Match skills with internships
    for index, opportunity in opportunities.iterrows():

        required_skills = str(
            opportunity["required_skills"]
        ).replace(";", ",")

        score, matching, missing = match_opportunity(
            student_skills,
            required_skills,
            str(opportunity["description"])
        )

        results.append({
            "title": opportunity["title"],
            "company": opportunity["company"],
            "domain": opportunity["domain"],
            "location": opportunity["location"],
            "mode": opportunity["mode"],
            "score": score,
            "matching": matching,
            "missing": missing
        })

    # STEP 5: Sort recommendations
    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    # STEP 6: Return results
    return {
        "candidate": result["candidate"],
        "student_skills": student_skills,
        "recommendations": results
    }
