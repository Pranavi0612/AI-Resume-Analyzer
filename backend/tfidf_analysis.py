
from sklearn.feature_extraction.text import TfidfVectorizer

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

words = vectorizer.get_feature_names_out()

print("===== TF-IDF ANALYSIS =====")

for index, word in enumerate(words):
    print(
        word,
        "Resume:",
        round(tfidf_matrix[0, index], 3),
        "Job Description:",
        round(tfidf_matrix[1, index], 3)
    )
