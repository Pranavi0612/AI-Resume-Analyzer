
from flask import Flask, render_template, request, send_file, session
import fitz
import re
from io import BytesIO
from xml.sax.saxutils import escape

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from sentence_transformers import SentenceTransformer, util

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.graphics.shapes import Drawing, String, Rect


app = Flask(__name__)
app.secret_key = "resume_analyzer_secret_key"


# LOAD SEMANTIC MODEL
model = SentenceTransformer("all-MiniLM-L6-v2")


# SKILLS DATABASE
skills_list = [
    "Python",
    "Java",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "Machine Learning",
    "Deep Learning",
    "Flask",
    "Django",
    "MongoDB",
    "C++"
]


# RESUME SECTIONS
resume_sections = {
    "Education": ["education", "qualification", "academic"],
    "Projects": ["projects", "project"],
    "Technical Skills": ["technical skills", "skills", "technologies"],
    "Experience": ["experience", "internship", "work experience"],
    "Certifications": ["certifications", "certificates", "certification"]
}


# CREATE GRAPHS FOR PDF
def create_score_chart(title, scores):

    width = 480
    row_height = 30
    height = 45 + (len(scores) * row_height)

    drawing = Drawing(width, height)

    drawing.add(String(
        0,
        height - 18,
        title,
        fontName="Helvetica-Bold",
        fontSize=11,
        fillColor=colors.HexColor("#173B67")
    ))

    label_width = 135
    bar_width = 270

    y = height - 55

    for label, score in scores:

        score = max(0, min(100, float(score)))

        drawing.add(String(
            0,
            y + 5,
            label,
            fontName="Helvetica",
            fontSize=9,
            fillColor=colors.black
        ))

        drawing.add(Rect(
            label_width,
            y,
            bar_width,
            13,
            fillColor=colors.HexColor("#E7EDF4"),
            strokeColor=None
        ))

        drawing.add(Rect(
            label_width,
            y,
            bar_width * score / 100,
            13,
            fillColor=colors.HexColor("#2878B5"),
            strokeColor=None
        ))

        drawing.add(String(
            label_width + bar_width + 8,
            y + 2,
            f"{score:.2f}%",
            fontName="Helvetica-Bold",
            fontSize=8,
            fillColor=colors.HexColor("#173B67")
        ))

        y -= row_height

    return drawing


# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# ANALYZE RESUME
@app.route("/analyze", methods=["POST"])
def analyze_resume():

    if "resume" not in request.files:
        return "Please upload a resume."

    file = request.files["resume"]

    job_description = request.form.get(
        "job_description", ""
    ).strip()

    if file.filename == "":
        return "Please select a PDF file."

    if not file.filename.lower().endswith(".pdf"):
        return "Only PDF files are allowed."

    if not job_description:
        return "Please enter a job description."

    try:

        # EXTRACT TEXT FROM PDF
        pdf_bytes = file.read()

        pdf_document = fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        resume_text = ""

        for page in pdf_document:
            resume_text += page.get_text()

        pdf_document.close()

        if not resume_text.strip():
            return "No selectable text found in the PDF."

        resume_text = resume_text.lower()
        job_description = job_description.lower()

        # CONTACT DETAILS
        emails = re.findall(
            r'[\w\.-]+@[\w\.-]+\.\w+',
            resume_text
        )

        phones = re.findall(
            r'(?<!\d)(?:\+91[- ]?)?[6-9]\d{9}(?!\d)',
            resume_text
        )

        # DETECT RESUME SKILLS
        resume_skills = []

        for skill in skills_list:

            pattern = (
                r'(?<![a-z0-9])'
                + re.escape(skill.lower())
                + r'(?![a-z0-9])'
            )

            if re.search(pattern, resume_text):
                resume_skills.append(skill)

        # FIND REQUIRED SKILLS
        required_skills = []

        for skill in skills_list:

            pattern = (
                r'(?<![a-z0-9])'
                + re.escape(skill.lower())
                + r'(?![a-z0-9])'
            )

            if re.search(pattern, job_description):
                required_skills.append(skill)

        # MATCHED SKILLS
        matched_skills = [
            skill for skill in required_skills
            if skill in resume_skills
        ]

        # MISSING SKILLS
        missing_skills = [
            skill for skill in required_skills
            if skill not in resume_skills
        ]

        # SKILL MATCH SCORE
        if required_skills:
            skill_score = (
                len(matched_skills) / len(required_skills)
            ) * 100
        else:
            skill_score = 0

        skill_score = round(skill_score, 2)

        # TF-IDF TEXT SIMILARITY
        vectorizer = TfidfVectorizer()

        tfidf_matrix = vectorizer.fit_transform([
            resume_text,
            job_description
        ])

        text_similarity = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:2]
        )[0][0]

        text_score = round(text_similarity * 100, 2)

        # SEMANTIC SIMILARITY
        resume_embedding = model.encode(resume_text)
        job_embedding = model.encode(job_description)

        semantic_similarity = util.cos_sim(
            resume_embedding,
            job_embedding
        ).item()

        semantic_score = max(
            0,
            min(100, semantic_similarity * 100)
        )

        semantic_score = round(semantic_score, 2)

        # OVERALL RESUME MATCH SCORE
        overall_score = round(
            (skill_score + text_score + semantic_score) / 3,
            2
        )

        # RESUME SECTION ANALYSIS
        section_results = {}

        for section, keywords in resume_sections.items():

            found = any(
                keyword in resume_text
                for keyword in keywords
            )

            section_results[section] = (
                "Present" if found else "Missing"
            )

        # RESUME COMPLETENESS SCORE
        present_sections = sum(
            1 for status in section_results.values()
            if status == "Present"
        )

        strength_score = round(
            (present_sections / len(resume_sections)) * 100,
            2
        )

        # IMPROVEMENT SUGGESTIONS
        suggestions = []

        if missing_skills:
            suggestions.append(
                "Consider adding relevant missing skills if you genuinely possess them: "
                + ", ".join(missing_skills)
            )
        else:
            suggestions.append(
                "All identified required skills are present in your resume."
            )

        if section_results["Projects"] == "Missing":
            suggestions.append(
                "Add a Projects section describing your academic or personal projects."
            )

        if section_results["Experience"] == "Missing":
            suggestions.append(
                "Include relevant internship, training, or practical experience if available."
            )

        if section_results["Certifications"] == "Missing":
            suggestions.append(
                "Add relevant certifications if you have completed any."
            )

        if section_results["Education"] == "Missing":
            suggestions.append(
                "Include your educational qualifications."
            )

        if text_score < 50:
            suggestions.append(
                "Improve keyword alignment by using relevant terms from the job description where appropriate."
            )

        if semantic_score < 60:
            suggestions.append(
                "Improve project and experience descriptions to explain their relevance to the job."
            )

        # SMART RESUME RECOMMENDATIONS
        resume_recommendations = []

        if missing_skills:
            resume_recommendations.append(
                "Review the missing job-related skills and learn or demonstrate them where appropriate."
            )

        if section_results["Projects"] == "Present":
            resume_recommendations.append(
                "Explain your project objectives, technologies used, and your contributions."
            )

        if section_results["Experience"] == "Present":
            resume_recommendations.append(
                "Describe your responsibilities and achievements clearly."
            )

        if strength_score < 100:
            resume_recommendations.append(
                "Improve resume completeness by adding relevant missing sections."
            )

        if not resume_recommendations:
            resume_recommendations.append(
                "Keep your resume updated with relevant projects, achievements, and skills."
            )

        # RESUME ANALYSIS SUMMARY
        strengths = []
        areas_to_improve = []

        if skill_score >= 70:
            strengths.append(
                "Good matching of skills with the job description."
            )

        if text_score >= 50:
            strengths.append(
                "Good keyword matching with the job description."
            )

        if semantic_score >= 60:
            strengths.append(
                "Resume content is semantically relevant to the job."
            )

        if strength_score >= 80:
            strengths.append(
                "Resume contains most of the important sections."
            )

        if matched_skills:
            strengths.append(
                "Matching skills: " + ", ".join(matched_skills)
            )

        if not strengths:
            strengths.append(
                "Your resume provides a starting point for improvement."
            )

        if skill_score < 70:
            areas_to_improve.append(
                "Improve relevant skill alignment with the job description."
            )

        if text_score < 50:
            areas_to_improve.append(
                "Include relevant keywords from the job description where appropriate."
            )

        if semantic_score < 60:
            areas_to_improve.append(
                "Improve descriptions of projects and experience to show their relevance."
            )

        if strength_score < 80:
            areas_to_improve.append(
                "Add missing resume sections where applicable."
            )

        if not areas_to_improve:
            areas_to_improve.append(
                "Continue improving project descriptions and keeping your resume updated."
            )

        # FINAL ASSESSMENT
        if overall_score >= 70:
            final_assessment = "Strong Resume Match"
        elif overall_score >= 45:
            final_assessment = "Moderate Resume Match"
        else:
            final_assessment = "Needs Improvement"

        # ANALYSIS SUMMARY
        analysis_summary = (
            f"Your resume achieved an overall match score of "
            f"{overall_score}%. The final assessment is "
            f"{final_assessment}. Review the strengths and improvement "
            f"suggestions to make your resume more relevant to the job description."
        )

        # STORE DATA FOR PDF REPORT
        report_data = {
            "emails": emails,
            "phones": phones,
            "overall_score": overall_score,
            "skill_score": skill_score,
            "text_score": text_score,
            "semantic_score": semantic_score,
            "strength_score": strength_score,
            "section_results": section_results,
            "resume_skills": resume_skills,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "suggestions": suggestions,
            "resume_recommendations": resume_recommendations,
            "final_assessment": final_assessment,
            "analysis_summary": analysis_summary,
            "strengths": strengths,
            "areas_to_improve": areas_to_improve
        }

        session["report_data"] = report_data

        # DISPLAY RESULTS
        return render_template(
            "results.html",
            emails=emails,
            phones=phones,
            overall_score=overall_score,
            skill_score=skill_score,
            text_score=text_score,
            semantic_score=semantic_score,
            strength_score=strength_score,
            section_results=section_results,
            resume_skills=resume_skills,
            matched_skills=matched_skills,
            missing_skills=missing_skills,
            suggestions=suggestions,
            resume_recommendations=resume_recommendations,
            final_assessment=final_assessment,
            analysis_summary=analysis_summary,
            strengths=strengths,
            areas_to_improve=areas_to_improve
        )

    except Exception as e:
        return f"An error occurred while analyzing the resume: {str(e)}"


# DOWNLOAD PDF REPORT
@app.route("/download-report")
def download_report():

    data = session.get("report_data")

    if not data:
        return "Please analyze a resume before downloading the report."

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        textColor=colors.HexColor("#173B67"),
        fontSize=20,
        spaceAfter=20
    )

    heading_style = ParagraphStyle(
        "ReportHeading",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#1769AA"),
        fontSize=13,
        spaceBefore=14,
        spaceAfter=8
    )

    normal_style = styles["BodyText"]

    story = []

    # REPORT TITLE
    story.append(
        Paragraph("AI RESUME ANALYSIS REPORT", title_style)
    )

    story.append(Spacer(1, 10))

    # CONTACT DETAILS
    story.append(
        Paragraph("CONTACT DETAILS", heading_style)
    )

    story.append(
        Paragraph(
            "Email: " + escape(", ".join(data.get("emails", []))),
            normal_style
        )
    )

    story.append(
        Paragraph(
            "Phone: " + escape(", ".join(data.get("phones", []))),
            normal_style
        )
    )

    # OVERALL SCORE
    story.append(
        Paragraph("OVERALL RESUME MATCH SCORE", heading_style)
    )

    story.append(
        Paragraph(
            f"<b>{data.get('overall_score', 0)}%</b>",
            normal_style
        )
    )

    # GRAPH 1: OVERALL MATCH SCORE
    story.append(
        create_score_chart(
            "OVERALL MATCH SCORE",
            [
                ("Overall Match", data.get("overall_score", 0))
            ]
        )
    )

    story.append(Spacer(1, 10))

    # MATCHING SCORES
    story.append(
        Paragraph("MATCHING SCORES", heading_style)
    )

    story.append(
        Paragraph(
            f"Skill Match: {data.get('skill_score', 0)}%",
            normal_style
        )
    )

    story.append(
        Paragraph(
            f"Text Similarity: {data.get('text_score', 0)}%",
            normal_style
        )
    )

    story.append(
        Paragraph(
            f"Semantic Similarity: {data.get('semantic_score', 0)}%",
            normal_style
        )
    )

    # GRAPH 2: MATCHING SCORES
    story.append(
        create_score_chart(
            "MATCHING SCORES DASHBOARD",
            [
                ("Skill Match", data.get("skill_score", 0)),
                ("Text Similarity", data.get("text_score", 0)),
                ("Semantic Similarity", data.get("semantic_score", 0))
            ]
        )
    )

    story.append(Spacer(1, 10))

    # RESUME COMPLETENESS
    story.append(
        Paragraph("RESUME STRENGTH ANALYSIS", heading_style)
    )

    story.append(
        Paragraph(
            f"Completeness Score: {data.get('strength_score', 0)}%",
            normal_style
        )
    )

    # GRAPH 3: RESUME COMPLETENESS
    story.append(
        create_score_chart(
            "RESUME COMPLETENESS",
            [
                ("Completeness", data.get("strength_score", 0))
            ]
        )
    )

    story.append(Spacer(1, 10))

    # SECTION ANALYSIS
    story.append(
        Paragraph("SECTION ANALYSIS", heading_style)
    )

    for section, status in data.get("section_results", {}).items():
        story.append(
            Paragraph(
                f"{escape(section)}: {escape(status)}",
                normal_style
            )
        )

    # DETECTED SKILLS
    story.append(
        Paragraph("DETECTED RESUME SKILLS", heading_style)
    )

    story.append(
        Paragraph(
            escape(", ".join(data.get("resume_skills", [])))
            or "No skills detected",
            normal_style
        )
    )

    # MATCHED SKILLS
    story.append(
        Paragraph("MATCHED SKILLS", heading_style)
    )

    story.append(
        Paragraph(
            escape(", ".join(data.get("matched_skills", [])))
            or "No matched skills",
            normal_style
        )
    )

    # MISSING SKILLS
    story.append(
        Paragraph("MISSING SKILLS", heading_style)
    )

    story.append(
        Paragraph(
            escape(", ".join(data.get("missing_skills", [])))
            or "No missing skills",
            normal_style
        )
    )

    # IMPROVEMENT SUGGESTIONS
    story.append(
        Paragraph("IMPROVEMENT SUGGESTIONS", heading_style)
    )

    for suggestion in data.get("suggestions", []):
        story.append(
            Paragraph(
                "&#8226; " + escape(suggestion),
                normal_style
            )
        )

    # SMART RECOMMENDATIONS
    story.append(
        Paragraph("SMART RESUME RECOMMENDATIONS", heading_style)
    )

    for recommendation in data.get("resume_recommendations", []):
        story.append(
            Paragraph(
                "&#8226; " + escape(recommendation),
                normal_style
            )
        )

    # RESUME ANALYSIS SUMMARY
    story.append(
        Paragraph("RESUME ANALYSIS SUMMARY", heading_style)
    )

    story.append(
        Paragraph(
            "<b>Final Assessment:</b> "
            + escape(data.get("final_assessment", "Not available")),
            normal_style
        )
    )

    story.append(
        Paragraph(
            "<b>Summary:</b> "
            + escape(data.get("analysis_summary", "Not available")),
            normal_style
        )
    )

    # KEY STRENGTHS
    story.append(
        Paragraph("KEY STRENGTHS", heading_style)
    )

    for item in data.get("strengths", []):
        story.append(
            Paragraph(
                "&#8226; " + escape(item),
                normal_style
            )
        )

    # AREAS TO IMPROVE
    story.append(
        Paragraph("AREAS TO IMPROVE", heading_style)
    )

    for item in data.get("areas_to_improve", []):
        story.append(
            Paragraph(
                "&#8226; " + escape(item),
                normal_style
            )
        )

    # BUILD PDF
    document.build(story)

    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="Resume_Analysis_Report.pdf",
        mimetype="application/pdf"
    )


# COMPARE MULTIPLE RESUMES
@app.route("/compare", methods=["POST"])
def compare_resumes():

    files = request.files.getlist("resumes")

    job_description = request.form.get(
        "job_description", ""
    ).strip().lower()

    if not files or not any(file.filename for file in files):
        return "Please upload at least one resume."

    if not job_description:
        return "Please enter a job description."

    if len(files) > 10:
        return "Please upload a maximum of 10 resumes at a time."

    # FIND REQUIRED SKILLS
    required_skills = []

    for skill in skills_list:

        pattern = (
            r'(?<![a-z0-9])'
            + re.escape(skill.lower())
            + r'(?![a-z0-9])'
        )

        if re.search(pattern, job_description):
            required_skills.append(skill)

    comparison_results = []

    # PROCESS EACH RESUME
    for file in files:

        if not file.filename:
            continue

        if not file.filename.lower().endswith(".pdf"):
            return f"{file.filename} is not a PDF file."

        try:

            pdf_bytes = file.read()

            pdf_document = fitz.open(
                stream=pdf_bytes,
                filetype="pdf"
            )

            resume_text = ""

            for page in pdf_document:
                resume_text += page.get_text()

            pdf_document.close()

            if not resume_text.strip():
                return f"No selectable text found in {file.filename}."

            resume_text = resume_text.lower()

            # DETECT SKILLS
            resume_skills = []

            for skill in skills_list:

                pattern = (
                    r'(?<![a-z0-9])'
                    + re.escape(skill.lower())
                    + r'(?![a-z0-9])'
                )

                if re.search(pattern, resume_text):
                    resume_skills.append(skill)

            # MATCHED SKILLS
            matched_skills = [
                skill for skill in required_skills
                if skill in resume_skills
            ]

            # SKILL SCORE
            if required_skills:
                skill_score = (
                    len(matched_skills) / len(required_skills)
                ) * 100
            else:
                skill_score = 0

            skill_score = round(skill_score, 2)

            # TEXT SIMILARITY
            vectorizer = TfidfVectorizer()

            tfidf_matrix = vectorizer.fit_transform([
                resume_text,
                job_description
            ])

            text_similarity = cosine_similarity(
                tfidf_matrix[0:1],
                tfidf_matrix[1:2]
            )[0][0]

            text_score = round(text_similarity * 100, 2)

            # SEMANTIC SIMILARITY
            resume_embedding = model.encode(resume_text)
            job_embedding = model.encode(job_description)

            semantic_similarity = util.cos_sim(
                resume_embedding,
                job_embedding
            ).item()

            semantic_score = round(
                max(0, min(100, semantic_similarity * 100)),
                2
            )

            # OVERALL SCORE
            overall_score = round(
                (
                    skill_score +
                    text_score +
                    semantic_score
                ) / 3,
                2
            )

            comparison_results.append({
                "filename": file.filename,
                "skill_score": skill_score,
                "text_score": text_score,
                "semantic_score": semantic_score,
                "overall_score": overall_score,
                "matched_skills": matched_skills
            })

        except Exception as e:
            return f"Error processing {file.filename}: {str(e)}"

    if not comparison_results:
        return "No valid resumes were available for comparison."

    # SORT RESULTS
    comparison_results.sort(
        key=lambda item: item["overall_score"],
        reverse=True
    )

    best_resume = comparison_results[0]

    return render_template(
        "compare.html",
        comparison_results=comparison_results,
        best_resume=best_resume
    )


# RUN APPLICATION
if __name__ == "__main__":
    app.run(debug=True)
