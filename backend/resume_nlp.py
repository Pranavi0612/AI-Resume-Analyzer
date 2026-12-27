
import pymupdf
import re
import nltk

from nltk.corpus import stopwords
from nltk.tokenize import wordpunct_tokenize

nltk.download('stopwords')

pdf_path = "dataset/SAMPLE_RESUME.pdf"

document = pymupdf.open(pdf_path)

resume_text = ""

for page in document:
    resume_text += page.get_text()

document.close()

# Convert to lowercase
resume_text = resume_text.lower()

# Remove punctuation and numbers
resume_text = re.sub(r'[^a-z\s]', '', resume_text)

# Tokenize text
words = wordpunct_tokenize(resume_text)

# Remove stopwords
stop_words = set(stopwords.words('english'))

filtered_words = [
    word for word in words
    if word not in stop_words
]

print("===== RESUME NLP ANALYSIS =====")

print("\nOriginal Resume Text:")
print(resume_text)

print("\nProcessed Resume Words:")
print(filtered_words)

print("\nTotal Words:", len(filtered_words))

print("\nNLP Processing Completed!")
