
import pymupdf
import re

pdf_path = "dataset/SAMPLE_RESUME.pdf"
job_path = "dataset/job_description.txt"

document = pymupdf.open(pdf_path)

resume_text = ""

for page in document:
    resume_text += page.get_text()

document.close()

with open(job_path, "r", encoding="utf-8") as file:
    job_text = file.read()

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

missing_skills = []

for skill in skills_list:
    if skill == "C++":
        pattern = r"C\+\+"
    else:
        pattern = r"\b" + re.escape(skill) + r"\b"

    required = re.search(pattern, job_text, re.IGNORECASE)
    available = re.search(pattern, resume_text, re.IGNORECASE)

    if required and not available:
        missing_skills.append(skill)

print("\n===== RESUME IMPROVEMENT SUGGESTIONS =====")

if missing_skills:
    print("\nSkills to consider developing:")

    for skill in missing_skills:
        print("-", skill)

    print("\nSuggestions:")

    print("1. Learn and practise the missing skills.")

    print("2. Build projects using these technologies.")

    print("3. Add relevant projects to your resume.")

    print("4. Include practical experience where applicable.")

else:
    print("All listed job requirements were found in the resume.")

print("\nAnalysis completed!")
