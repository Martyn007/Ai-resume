"""
NLP ENGINE
----------
The core AI logic: extract text -> clean text -> TF-IDF vectorize
-> cosine similarity -> skill extraction -> final report
"""

import spacy
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Basic tokenizer + stopword list (no big model download needed)
nlp = spacy.blank("en")

SKILL_LIST = [
    "python", "django", "sql", "postgresql", "mysql", "pandas", "numpy",
    "matplotlib", "seaborn", "scikit-learn", "machine learning", "deep learning",
    "react", "java", "android", "power bi", "tableau", "nlp", "spacy",
    "tf-idf", "data visualization", "rest api", "git", "github",
    "html", "css", "javascript", "aws", "docker", "kubernetes",
    "excel", "statistics", "data analysis", "data engineering",
]


def extract_text_from_file(file_obj):
    """Extracts raw text from an uploaded resume file (PDF or TXT)."""
    name = file_obj.name.lower()

    if name.endswith(".pdf"):
        reader = PdfReader(file_obj)
        text = ""
        for page in reader.pages:
            text += (page.extract_text() or "") + " "
        return text

    file_obj.seek(0)
    raw = file_obj.read()
    if isinstance(raw, bytes):
        raw = raw.decode("utf-8", errors="ignore")
    return raw


def clean_text(text):
    """Tokenize -> lowercase -> remove punctuation -> remove stopwords."""
    doc = nlp(text)
    clean_tokens = [
        token.text.lower()
        for token in doc
        if not token.is_punct and not token.is_stop and not token.is_space
    ]
    return " ".join(clean_tokens)


def calculate_text_similarity(resume_text, job_text):
    """TF-IDF + cosine similarity -> overall similarity score (0-100)."""
    cleaned_resume = clean_text(resume_text)
    cleaned_job = clean_text(job_text)

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform([cleaned_resume, cleaned_job])

    similarity = cosine_similarity(tfidf_matrix[0], tfidf_matrix[1])[0][0]
    return round(similarity * 100, 2)


def extract_skills(text, skill_list=SKILL_LIST):
    text_lower = text.lower()
    return [skill for skill in skill_list if skill in text_lower]


def compare_skills(resume_text, job_text):
    resume_skills = set(extract_skills(resume_text))
    job_skills = set(extract_skills(job_text))

    matched = sorted(resume_skills & job_skills)
    missing = sorted(job_skills - resume_skills)
    extra = sorted(resume_skills - job_skills)

    return {"matched": matched, "missing": missing, "extra": extra}


def analyze_resume(resume_file_obj, job_text):
    """Full pipeline entry point used by the Django view."""
    resume_text = extract_text_from_file(resume_file_obj)

    overall_similarity = calculate_text_similarity(resume_text, job_text)

    skills_result = compare_skills(resume_text, job_text)
    matched_count = len(skills_result["matched"])
    missing_count = len(skills_result["missing"])
    skill_match_pct = round(
        matched_count / max(matched_count + missing_count, 1) * 100, 2
    )

    final_score = round((overall_similarity * 0.3) + (skill_match_pct * 0.7), 2)

    if final_score >= 75:
        verdict = "Strong Match"
    elif final_score >= 50:
        verdict = "Moderate Match"
    else:
        verdict = "Weak Match"

    return {
        "overall_text_similarity": overall_similarity,
        "skill_match_percentage": skill_match_pct,
        "matched_skills": skills_result["matched"],
        "missing_skills": skills_result["missing"],
        "extra_skills": skills_result["extra"],
        "final_score": final_score,
        "verdict": verdict,
    }