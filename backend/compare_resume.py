
import pymupdf
import re

pdf_path = "dataset/SAMPLE_RESUME.pdf"
job_path = "dataset/job_description.txt"

# Read resume PDF
document = pymupdf.open(pdf_path)

resume_text = ""

for page in document:
    resume_text += page.get_text()

document.close()

# Read job description
with open(job_path, "r", encoding="utf-8") as file:
    job_text = file.read()

# Skills to check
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

# Find skills in resume and job description
resume_skills = []
required_skills = []

for skill in skills_list:
    if skill == "C++":
        pattern = r"C\+\+"
    else:
        pattern = r"\b" + re.escape(skill) + r"\b"

    if re.search(pattern, resume_text, re.IGNORECASE):
        resume_skills.append(skill)

    if re.search(pattern, job_text, re.IGNORECASE):
        required_skills.append(skill)

# Compare skills
matched_skills = []

for skill in required_skills:
    if skill in resume_skills:
        matched_skills.append(skill)

missing_skills = []

for skill in required_skills:
    if skill not in resume_skills:
        missing_skills.append(skill)

# Calculate match percentage
if len(required_skills) > 0:
    match_percentage = (
        len(matched_skills) / len(required_skills)
    ) * 100
else:
    match_percentage = 0

# Display results
print("\n===== RESUME ANALYSIS REPORT =====")

print("\nResume Skills:", resume_skills)

print("\nRequired Skills:", required_skills)

print("\nMatched Skills:")

for skill in matched_skills:
    print("-", skill)

print("\nMissing Skills:")

for skill in missing_skills:
    print("-", skill)

print("\nSkill Match Percentage:",
      round(match_percentage, 2), "%")
