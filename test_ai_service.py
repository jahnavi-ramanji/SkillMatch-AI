
from ai_service import get_recommendations

# Open sample resume
with open("sample_resume.pdf", "rb") as file:
    resume_data = file.read()

# Get AI recommendations
result = get_recommendations(resume_data)

print("\n===== CANDIDATE DETAILS =====")
print(result["candidate"])

print("\n===== EXTRACTED SKILLS =====")
print(result["student_skills"])

print("\n===== TOP INTERNSHIP RECOMMENDATIONS =====")

for internship in result["recommendations"]:

    print("\nInternship:", internship["title"])
    print("Company:", internship["company"])
    print("Matching Score:", internship["score"], "%")
    print("Matching Skills:", internship["matching"])
    print("Missing Skills:", internship["missing"])
