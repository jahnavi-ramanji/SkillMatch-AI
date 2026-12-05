
import pandas as pd

from resume_service import process_resume
from matching_engine import match_opportunity

# STEP 1: Read the resume
with open("sample_resume.pdf", "rb") as file:
    result = process_resume(file.read())

# STEP 2: Extract student skills
student_skills = []

for category, skills in result["skills"]["by_category"].items():
    student_skills.extend(skills)

print("EXTRACTED STUDENT SKILLS:")
print(student_skills)

# STEP 3: Load internship data from CSV
opportunities = pd.read_csv("opportunities.csv")

# STEP 4: Match student skills with internships
results = []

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

# STEP 5: Rank internships
results.sort(
    key=lambda x: x["score"],
    reverse=True
)

# STEP 6: Display recommendations
print("\n===== TOP INTERNSHIP RECOMMENDATIONS =====")

for result in results:

    print("\nInternship:", result["title"])
    print("Company:", result["company"])
    print("Domain:", result["domain"])
    print("Location:", result["location"])
    print("Mode:", result["mode"])
    print("Matching Score:", result["score"], "%")
    print("Matching Skills:", result["matching"])
    print("Missing Skills:", result["missing"])
    print("-----------------------------------")

# STEP 7: Skill gap analysis
print("\n===== SKILL GAP ANALYSIS =====")

skill_gaps = {}

for result in results:
    for skill in result["missing"]:
        if skill in skill_gaps:
            skill_gaps[skill] += 1
        else:
            skill_gaps[skill] = 1

sorted_gaps = sorted(
    skill_gaps.items(),
    key=lambda x: x[1],
    reverse=True
)

for skill, count in sorted_gaps:
    print(skill, "-", count, "internship(s)")
