
import pymupdf
import re

pdf_path = "dataset/SAMPLE_RESUME.pdf"

document = pymupdf.open(pdf_path)

resume_text = ""

for page in document:
    resume_text += page.get_text()

document.close()

email = re.findall(
    r'[\w.+-]+@[\w-]+\.[\w.-]+',
    resume_text
)

phone = re.findall(
    r'\b(?:\+91[\s-]?)?[6-9]\d{9}\b',
    resume_text
)

print("===== EXTRACTED DETAILS =====")

print("Email:", email)
print("Phone Number:", phone)
