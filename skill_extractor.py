
import re

SKILL_CATEGORIES = {
    "Programming Languages": [
        "Python", "Java", "C", "C++", "JavaScript"
    ],

    "Web Development": [
        "HTML", "CSS", "React", "Django", "Flask"
    ],

    "Data Science": [
        "SQL", "Pandas", "NumPy", "Data Science"
    ],

    "AI and Machine Learning": [
        "Machine Learning", "Deep Learning",
        "TensorFlow", "PyTorch"
    ],

    "Tools": [
        "Git", "GitHub"
    ],

    "Soft Skills": [
        "Communication", "Problem Solving"
    ]
}


def extract_skills(text):
    extracted = {}

    for category, skills in SKILL_CATEGORIES.items():
        found = []

        for skill in skills:
            pattern = r"\b" + re.escape(skill) + r"\b"

            if re.search(pattern, text, re.IGNORECASE):
                found.append(skill)

        if found:
            extracted[category] = found

    return extracted
