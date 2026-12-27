
import pymupdf
import re

print("=" * 45)
print("          AI RESUME ANALYZER")
print("=" * 45)

pdf_path = "dataset/SAMPLE_RESUME.pdf"
job_path = "dataset/job_description.txt"

# Read resume
document = pymupdf.open(pdf_path)

resume_text = ""

for page in document:
    resume_text += page.get_text()

document.close()

# Read job description
with open(job_path, "r", encoding="utf-8") as file:
    job_text = file.read()

# Extract email
emails = re.findall(
    r'[\w.+-]+@[\w-]+\.[\w.-]+',
    resume_text
)

# Extract phone
phones = re.findall(
    r'\b(?:\+91[\s-]?)?[6-9]\d{9}\b',
    resume_text
)

# Skills database
skills_list = [
    "Python", "Java", "SQL", "HTML", "CSS",
    "JavaScript", "Machine Learning",
    "Deep Learning", "Flask", "Django",
    "MongoDB", "C++"
]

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
matched_skills = [
    skill for skill in required_skills
    if skill in resume_skills
]

missing_skills = [
    skill for skill in required_skills
    if skill not in resume_skills
]

# Calculate percentage
if required_skills:
    percentage = (
        len(matched_skills) / len(required_skills)
    ) * 100
else:
    percentage = 0

# Display report
print("\n===== CONTACT INFORMATION =====")

print("Email:", emails if emails else "Not found")
print("Phone:", phones if phones else "Not found")

print("\n===== RESUME SKILLS =====")

for skill in resume_skills:
    print("-", skill)

print("\n===== MATCHED SKILLS =====")

for skill in matched_skills:
    print("-", skill)

print("\n===== MISSING SKILLS =====")

for skill in missing_skills:
    print("-", skill)

print("\n===== FINAL RESULT =====")

print("Required Skills:", len(required_skills))
print("Matched Skills:", len(matched_skills))
print("Match Percentage:", round(percentage, 2), "%")

print("\n===== IMPROVEMENT SUGGESTIONS =====")

if missing_skills:
    for skill in missing_skills:
        print("Consider developing:", skill)

    print("Build relevant projects and add genuine experience.")
else:
    print("All listed job requirements were found.")

print("\n===== ANALYSIS COMPLETED =====")
