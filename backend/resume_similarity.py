
import pymupdf
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

pdf_path = "dataset/SAMPLE_RESUME.pdf"
job_path = "dataset/job_description.txt"

document = pymupdf.open(pdf_path)

resume_text = "\n".join(
    page.get_text() for page in document
)

document.close()

with open(job_path, "r", encoding="utf-8") as file:
    job_text = file.read()

if not resume_text.strip():
    print("No selectable text found in the PDF.")

elif not job_text.strip():
    print("Job description is empty.")

else:
    vectorizer = TfidfVectorizer(stop_words="english")

    tfidf_matrix = vectorizer.fit_transform(
        [resume_text, job_text]
    )

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )

    score = similarity[0][0] * 100

    print("\n===== RESUME AND JOB DESCRIPTION SIMILARITY =====")
    print(f"Text Similarity: {score:.2f}%")
