
import re
import nltk

from nltk.corpus import stopwords
from nltk.tokenize import wordpunct_tokenize

nltk.download('stopwords')

text = """
I have Experience in Python, JAVA and Machine Learning!
I developed projects using Flask and SQL.
"""

# Convert text to lowercase
text = text.lower()

# Remove punctuation and numbers
text = re.sub(r'[^a-z\s]', '', text)

# Tokenization
words = wordpunct_tokenize(text)

# Remove stopwords
stop_words = set(stopwords.words('english'))

filtered_words = [
    word for word in words
    if word not in stop_words
]

print("Original Text:")
print(text)

print("\nTokenized Words:")
print(words)

print("\nAfter Stopword Removal:")
print(filtered_words)
