
from matching_engine import match_opportunity

# Student skills
student_skills = [
    "Python",
    "SQL",
    "Machine Learning",
    "Data Analysis"
]

# Multiple internship opportunities
opportunities = [

    {
        "title": "Python Developer",
        "required_skills": "Python, SQL, Django",
        "description": "Develop applications using Python and databases."
    },

    {
        "title": "Machine Learning Intern",
        "required_skills": "Python, Machine Learning, Deep Learning",
        "description": "Build machine learning models and analyse data."
    },

    {
        "title": "Data Analyst",
        "required_skills": "Python, SQL, Excel",
        "description": "Analyse datasets and prepare reports."
    },

    {
        "title": "Web Developer",
        "required_skills": "HTML, CSS, JavaScript",
        "description": "Develop websites and web applications."
    }
]

# Store recommendations
results = []

# Compare student with every internship
for opportunity in opportunities:

    score, matching, missing = match_opportunity(
        student_skills,
        opportunity["required_skills"],
        opportunity["description"]
    )

    results.append({
        "title": opportunity["title"],
        "score": score,
        "matching": matching,
        "missing": missing
    })


# Sort internships by similarity score
results.sort(
    key=lambda x: x["score"],
    reverse=True
)


# Display recommendations
print("\n===== SKILLBRIDGE AI RECOMMENDATIONS =====")

for result in results:

    print("\nInternship:", result["title"])
    print("Similarity Score:", result["score"], "%")
    print("Matching Skills:", result["matching"])
    
print("Missing Skills:", result["missing"])

# Generate explanation
if len(result["matching"]) > 0:

    print("Why recommended:")
    print(
        "Your skills match:",
        ", ".join(result["matching"])
    )

else:
    print("Why recommended:")
    print("Limited direct skill matches found.")

if len(result["missing"]) > 0:

    print(
        "Suggested skills to learn:",
        ", ".join(result["missing"])
    )

print("-----------------------------------")

# SKILL GAP ANALYZER

print("\n===== SKILL GAP ANALYSIS =====")

skill_gaps = {}

# Count missing skills
for result in results:

    for skill in result["missing"]:

        if skill in skill_gaps:
            skill_gaps[skill] += 1
        else:
            skill_gaps[skill] = 1

# Sort skills by demand
sorted_gaps = sorted(
    skill_gaps.items(),
    key=lambda x: x[1],
    reverse=True
)

# Display missing skills
print("\nSkills you should learn:")

for skill, count in sorted_gaps:

    print(skill, "-", count, "internship(s) require this skill")
