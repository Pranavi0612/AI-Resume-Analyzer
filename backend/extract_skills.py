
import pymupdf
import re

pdf_path = "dataset/SAMPLE_RESUME.pdf"

document = pymupdf.open(pdf_path)

resume_text = ""

for page in document:
    resume_text += page.get_text()

document.close()

skills_list = [
    "Python",
    "Java",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "Machine Learning",
    "Deep Learning",
    "Flask",
    "Django",
    "MongoDB",
    "C++"
]

detected_skills = []

for skill in skills_list:
    if skill == "C++":
        pattern = r"C\+\+"
    else:
        pattern = r"\b" + re.escape(skill) + r"\b"

    if re.search(pattern, resume_text, re.IGNORECASE):
        detected_skills.append(skill)

print("===== DETECTED TECHNICAL SKILLS =====")

for skill in detected_skills:
    print("-", skill)

print("\nTotal Skills Detected:", len(detected_skills))
