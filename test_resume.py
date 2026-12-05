
import json

from resume_service import process_resume


# Sample resume content for testing
sample_resume = b"""%PDF-1.4
"""


def test_resume_processing():

    print("Testing SkillMatch AI Resume Processing")

    # Use a real PDF file for this test.
    with open("sample_student_resume.pdf", "rb") as file:
        result = process_resume(file.read())

    print("\nCANDIDATE DETAILS")
    print(json.dumps(result["candidate"], indent=4))

    print("\nEXTRACTED SKILLS")
    print(json.dumps(result["skills"], indent=4))

    print("\nRESUME SECTIONS")
    print(json.dumps(result["resume_sections"], indent=4))

    print("\nFILE INFORMATION")
    print(json.dumps(result["file"], indent=4))

    # Verify the output structure
    assert "candidate" in result
    assert "skills" in result
    assert "resume_sections" in result
    assert "resume_text" in result

    print("\nSUCCESS: Resume processing test completed!")


if __name__ == "__main__":
    test_resume_processing()
