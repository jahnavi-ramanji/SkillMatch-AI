
import hashlib
from io import BytesIO
from datetime import datetime, timezone

from pypdf import PdfReader

from resume_parser import extract_text_from_pdf
from skill_extractor import extract_skills
from candidate_extractor import (
    extract_candidate_details,
    extract_sections
)


def process_resume(uploaded_file):

    # Read uploaded PDF
    file_bytes = (
        uploaded_file.getvalue()
        if hasattr(uploaded_file, "getvalue")
        else uploaded_file
    )

    if not file_bytes:
        raise ValueError("The uploaded file is empty.")

    # Validate PDF
    if not file_bytes.startswith(b"%PDF"):
        raise ValueError("Please upload a valid PDF file.")

    # File information
    file_hash = hashlib.sha256(file_bytes).hexdigest()

    pdf = BytesIO(file_bytes)

    reader = PdfReader(pdf)

    if reader.is_encrypted:
        raise ValueError("Password-protected PDFs are not supported.")

    page_count = len(reader.pages)

    if page_count == 0:
        raise ValueError("The PDF contains no pages.")

    # Extract resume text
    resume_text = extract_text_from_pdf(
        BytesIO(file_bytes)
    )

    if not resume_text.strip():
        raise ValueError(
            "No readable text found. The PDF may be scanned."
        )

    # Extract candidate information
    candidate = extract_candidate_details(resume_text)

    # Extract and categorise skills
    skills = extract_skills(resume_text)

    total_skills = sum(
        len(items) for items in skills.values()
    )

    # Extract resume sections
    sections = extract_sections(resume_text)

    # Prepare structured output
    result = {
        "schema_version": "1.0",

        "module": "Member 1 - Resume Processing",

        "processed_at": datetime.now(
            timezone.utc
        ).isoformat(),

        "file": {
            "file_name": getattr(
                uploaded_file, "name", "resume.pdf"
            ),
            "file_hash_sha256": file_hash,
            "file_size_bytes": len(file_bytes),
            "page_count": page_count
        },

        "candidate": candidate,

        "skills": {
            "by_category": skills,
            "total_skills": total_skills,
            "categories": list(skills.keys())
        },

        "resume_sections": sections,

        "resume_text": resume_text
    }

    return result
