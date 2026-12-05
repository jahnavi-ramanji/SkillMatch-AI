
import re


SECTION_ALIASES = {
    "education": [
        "education", "academic background", "academic qualifications"
    ],
    "projects": [
        "projects", "academic projects", "personal projects",
        "project experience"
    ],
    "experience": [
        "experience", "work experience", "professional experience",
        "internship", "internships"
    ]
}

ALL_SECTION_HEADINGS = {
    heading
    for headings in SECTION_ALIASES.values()
    for heading in headings
}


def clean_lines(text):
    return [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]


def extract_email(text):
    match = re.search(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        text
    )
    return match.group(0) if match else None


def extract_phone(text):
    matches = re.findall(
        r"(?<!\w)(?:\+?\d{1,3}[-.\s]?)?"
        r"(?:\d[-.\s]?){9,12}\d(?!\w)",
        text
    )

    for match in matches:
        digits = re.sub(r"\D", "", match)

        if 10 <= len(digits) <= 13:
            return match.strip()

    return None


def extract_name(text):
    lines = clean_lines(text)

    excluded = {
        "resume", "curriculum vitae", "cv",
        "personal details", "contact"
    }

    for line in lines[:8]:
        cleaned = line.strip(" |,-")

        if cleaned.lower() in excluded:
            continue

        if "@" in cleaned:
            continue

        if re.search(r"\d", cleaned):
            continue

        if len(cleaned.split()) > 5:
            continue

        if re.search(
            r"\b(education|skills|projects|experience|"
            r"objective|summary)\b",
            cleaned,
            re.IGNORECASE
        ):
            continue

        if re.fullmatch(r"[A-Za-z][A-Za-z .'-]{1,59}", cleaned):
            return cleaned

    return None


def normalise_heading(line):
    return re.sub(r"[^a-z ]", "", line.lower()).strip()


def extract_sections(text):
    sections = {
        "education": [],
        "projects": [],
        "experience": []
    }

    current_section = None

    for line in clean_lines(text):
        heading = normalise_heading(line)

        matched_section = None

        for section, aliases in SECTION_ALIASES.items():
            if heading in aliases:
                matched_section = section
                break

        if matched_section:
            current_section = matched_section
            continue

        # Stop collecting when another common resume heading appears.
        if heading in ALL_SECTION_HEADINGS:
            current_section = None
            continue

        if re.fullmatch(
            r"(skills|technical skills|soft skills|"
            r"certifications|certificates|summary|"
            r"career objective|objective|achievements|"
            r"languages|interests|hobbies)",
            heading
        ):
            current_section = None
            continue

        if current_section:
            sections[current_section].append(line)

    return sections


def extract_candidate_details(text):
    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text)
    }
