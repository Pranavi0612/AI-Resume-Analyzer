
from sentence_transformers import SentenceTransformer, util

# Load the pretrained AI model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Sample resume and job description sentences
resume_text = """
Developed predictive models using Python.
Worked on data analysis and machine learning projects.
"""

job_description = """
Machine Learning experience is required.
Candidates should know Python and predictive analytics.
"""

# Convert text into numerical embeddings
resume_embedding = model.encode(resume_text, convert_to_tensor=True)

job_embedding = model.encode(job_description, convert_to_tensor=True)

# Calculate semantic similarity
similarity = util.cos_sim(
    resume_embedding,
    job_embedding
)

score = similarity.item() * 100

print("===== SEMANTIC RESUME MATCHING =====")
print("Semantic Similarity Score:", round(score, 2), "%")
