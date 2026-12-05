
from resume_service import process_resume

with open("sample_resume.pdf", "rb") as file:
    result = process_resume(file.read())

print("RESUME PROCESSING SUCCESSFUL")

print("\nCandidate details:")
print(result["candidate"])

print("\nExtracted skills:")
print(result["skills"]["by_category"])
