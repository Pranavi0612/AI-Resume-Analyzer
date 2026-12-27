
import pymupdf
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# File paths
pdf_path = "dataset/SAMPLE_RESUME.pdf"
job_path = "dataset/job_description.txt"

# Read resume PDF
document = pymupdf.open(pdf_path)

resume_text = "\n".join(
    page.get_text() for page in document
)

document.close()

# Read job description
with open(job_path, "r", encoding="utf-8") as file:
    job_text = file.read()

if not resume_text.strip() or not job_text.strip():
    print("Resume or job description is empty.")
    raise SystemExit

# Extract email and phone
emails = re.findall(
    r'[\w.+-]+@[\w-]+\.[\w.-]+',
    resume_text
)

phones = re.findall(
    r'\b(?:\+91[\s-]?)?[6-9]\d{9}\b',
    resume_text
)

# Define technical skills
skills_list = [
    "Python", "Java", "SQL", "HTML", "CSS",
    "JavaScript", "Machine Learning",
    "Deep Learning", "Flask", "Django",
    "MongoDB", "C++"
]

# Detect resume skills
resume_skills = []

for skill in skills_list:
    pattern = r"\b" + re.escape(skill) + r"\b"

    if skill == "C++":
        pattern = r"C\+\+"

    if re.search(pattern, resume_text, re.IGNORECASE):
        resume_skills.append(skill)

# Detect required job skills
required_skills = []

for skill in skills_list:
    pattern = r"\b" + re.escape(skill) + r"\b"

    if skill == "C++":
        pattern = r"C\+\+"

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

if required_skills:
    skill_score = (
        len(matched_skills) / len(required_skills)
    ) * 100
else:
    skill_score = 0

# Calculate TF-IDF cosine similarity
vectorizer = TfidfVectorizer(stop_words="english")

tfidf_matrix = vectorizer.fit_transform(
    [resume_text, job_text]
)

similarity = cosine_similarity(
    tfidf_matrix[0:1],
    tfidf_matrix[1:2]
)

text_score = similarity[0][0] * 100

# Display complete report
print("\n====================================")
print("       AI RESUME ANALYZER")
print("====================================")

print("\n===== CONTACT DETAILS =====")
print("Email:", emails if emails else "Not found")
print("Phone:", phones if phones else "Not found")

print("\n===== DETECTED RESUME SKILLS =====")
print(resume_skills)

print("\n===== MATCHED SKILLS =====")
print(matched_skills)

print("\n===== MISSING SKILLS =====")
print(missing_skills)

print("\n===== MATCHING SCORES =====")
print(f"Skill Match: {skill_score:.2f}%")
print(f"Text Similarity: {text_score:.2f}%")

print("\n===== IMPROVEMENT SUGGESTIONS =====")

if missing_skills:
    for skill in missing_skills:
        print("- Consider learning:", skill)
else:
    print("All listed required skills were detected.")

print("\nAdd relevant projects and genuine experience")
print("to make your resume more informative.")

print("\n===== ANALYSIS COMPLETED =====")
