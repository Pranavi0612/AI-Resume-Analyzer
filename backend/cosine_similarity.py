
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

resume = """
I have experience in Python, Java and SQL.
I developed projects using Machine Learning.
"""

job_description = """
We are looking for a Python developer.
Knowledge of SQL, Flask and Machine Learning is required.
"""

documents = [resume, job_description]

vectorizer = TfidfVectorizer()

tfidf_matrix = vectorizer.fit_transform(documents)

similarity = cosine_similarity(
    tfidf_matrix[0:1],
    tfidf_matrix[1:2]
)

score = similarity[0][0] * 100

print("===== RESUME MATCHING RESULT =====")

print("Cosine Similarity:", round(score, 2), "%")
