
from sentence_transformers import SentenceTransformer
import numpy as np

# Load AI model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Function to compare student and internship
def match_opportunity(student_skills, required_skills, description):

    student_text = " ".join(student_skills)

    opportunity_text = description + " " + required_skills

    # Generate embeddings
    student_embedding = model.encode(
        student_text,
        normalize_embeddings=True
    )

    opportunity_embedding = model.encode(
        opportunity_text,
        normalize_embeddings=True
    )

    # Calculate similarity
    score = np.dot(
        student_embedding,
        opportunity_embedding
    ) * 100

    # Find matching and missing skills
    student = [s.strip().lower() for s in student_skills]

    required = [
        s.strip().lower()
        for s in required_skills.split(",")
    ]

    matching = []
    missing = []

    for skill in required:
        if skill in student:
            matching.append(skill)
        else:
            missing.append(skill)

    # Calculate skill coverage
    if len(required) > 0:
        skill_score = (len(matching) / len(required)) * 100
    else:
        skill_score = 0

# Combine both scores
    final_score = (0.7 * skill_score) + (0.3 * score)

    return round(float(final_score), 2), matching, missing
