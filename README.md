# AI Resume Analyzer

An AI-powered web application that analyzes resumes against job descriptions using Machine Learning and Natural Language Processing (NLP).

## Project Overview

The AI Resume Analyzer helps users evaluate how well a resume matches a particular job description. It extracts relevant information, identifies skills, calculates similarity scores, and provides suggestions to improve the resume.

## Features

- **PDF Resume Upload:** Upload resumes in PDF format.
- **Contact Information Extraction:** Detect email addresses and phone numbers.
- **Skill Extraction:** Identify technical skills from resumes.
- **Skill Matching:** Compare resume skills with job requirements.
- **TF-IDF Similarity:** Calculate text similarity using TF-IDF and cosine similarity.
- **Semantic Similarity:** Use Sentence Transformers to understand the meaning of resume content.
- **Resume Completeness:** Check important resume sections.
- **Improvement Suggestions:** Identify missing skills and suggest improvements.
- **Resume Comparison:** Compare multiple resumes and rank them based on matching scores.
- **Visual Dashboard:** Display analysis results through charts.
- **PDF Report:** Download the resume analysis report.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend | Flask |
| Frontend | HTML, CSS |
| Machine Learning | Scikit-learn |
| NLP | NLTK, Sentence Transformers |
| Text Similarity | TF-IDF, Cosine Similarity |
| PDF Processing | PyMuPDF |
| PDF Report Generation | ReportLab |

## Project Structure

```text
AI-Resume-Analyzer/
│
├── backend/
│   ├── app.py
│   ├── templates/
│   │   ├── index.html
│   │   ├── results.html
│   │   └── compare.html
│   └── static/
│       └── css/
│           └── style.css
│
├── dataset/
│   └── job_description.txt
│
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Pranavi0612/AI-Resume-Analyzer.git
```

### 2. Open the project folder

```bash
cd AI-Resume-Analyzer
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install required libraries

```bash
pip install flask pymupdf scikit-learn sentence-transformers reportlab nltk matplotlib
```

### 6. Run the application

```bash
python backend/app.py
```

### 7. Open in your browser

```text
http://127.0.0.1:5000/
```

## How It Works

1. Upload a PDF resume.
2. Enter the job description.
3. The application extracts resume text and contact information.
4. It identifies skills and checks matching skills.
5. It calculates TF-IDF and semantic similarity scores.
6. It evaluates resume completeness.
7. It generates improvement suggestions.
8. It displays results through a dashboard and downloadable PDF report.

## Future Enhancements

- Support for DOCX resumes.
- Integration with a larger job description dataset.
- Improved skill extraction.
- Cloud deployment.
- Enhanced user interface.

## Author

**Pranavi**

B.Tech – Artificial Intelligence and Machine Learning

GitHub: https://github.com/Pranavi0612

---

*This project was developed as an academic project to apply Machine Learning and NLP concepts to resume analysis.*
## Screenshots

### Home Page
![Home Page](screenshots/home.png.jpeg)

### Resume Analysis Results
![Results](screenshots/results.png.jpeg)

### Resume Comparison
![Comparison](screenshots/comparison.png.jpeg)

### Downloadable PDF Report
![PDF Report](screenshots/report.png.jpeg)