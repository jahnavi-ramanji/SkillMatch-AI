
from sentence_transformers import SentenceTransformer
import numpy as np

# Load AI model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Two sentences
student = "I know Python, SQL and machine learning"

internship = "Looking for a Python developer with SQL knowledge"

# Convert into embeddings
student_embedding = model.encode(
    student,
    normalize_embeddings=True
)

internship_embedding = model.encode(
    internship,
    normalize_embeddings=True
)

# Calculate cosine similarity
similarity = np.dot(
    student_embedding,
    internship_embedding
)

print("Similarity score:", round(float(similarity) * 100, 2), "%")
