import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

TECH_KEYWORDS = {
    "python", "java", "javascript", "typescript", "c++", "c#", "ruby", "go",
    "angular", "react", "vue", "fastapi", "django", "spring", "node.js",
    "sql", "nosql", "mongodb", "postgresql", "docker", "kubernetes", "aws", "azure", "git"
}

SOFT_KEYWORDS = {
    "teamwork", "communication", "leadership", "agile", "scrum", "problem solving", "mentoring"
}

def clean_text(text: str) -> str:
    return re.sub(r'[^a-zA-Z0-9\s]', '', text.lower())

def extract_entities(text: str) -> dict:
    cleaned = clean_text(text)
    words = set(cleaned.split())
    tech_skills = list(TECH_KEYWORDS.intersection(words))
    soft_skills = list(SOFT_KEYWORDS.intersection(words))

    years = re.findall(r'\b(199[0-9]|20[0-2][0-9])\b', text)

    return {
        "tech": tech_skills,
        "soft": soft_skills,
        "years": sorted(list(set(years)))
    }

def calculate_ai_match_score(resume_text: str, job_text: str) -> float:
    vectorizer = TfidfVectorizer(stop_words="english")

    try:
        tfidf_matrix = vectorizer.fit_transform([clean_text(resume_text), clean_text(job_text)])
        score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]

        return float(score)
    except ValueError:
        return 0.0

def analyse_data(resume_text: str, job_text: str) -> dict:
    if not resume_text.strip() or not job_text.strip():
        raise ValueError("Resume and Job description cannot be empty.")

    match_score =  calculate_ai_match_score(resume_text, job_text)
    
    resume_entities = extract_entities(resume_text)
    job_entities = extract_entities(job_text)

    relevant_tech = [s for s in resume_entities["tech"] if s in job_entities["tech"]]
    relevant_soft = [s for s in resume_entities["soft"] if s in job_entities["soft"]]

    all_found_skills = relevant_tech + relevant_soft

    if job_entities["tech"]:
        skill_match_ratio = len(relevant_tech) / len(job_entities["tech"])
        match_score = (match_score * 0.5) + (skill_match_ratio * 0.5)

    questions = []

    for tech in relevant_tech:
        questions.append(f"In your CV, you mentioned experience with {tech.capitalize()}. Can you explain the architecture of a pipeline/system where you implemented it, and what challenges you faced?")

    for soft in relevant_soft:
        questions.append(f"You claim to have strong {soft} skills. Could you share a specific scenario from your past where this skill was critical to a project's success?")

    if resume_entities["years"]:
        oldest = min(resume_entities["years"])
        newest = max(resume_entities["years"])

        if oldest != newest:
            questions.append(f"I see your listed experience spans from {oldest} to {newest}. How has your approach to software development evolved over this timeframe?")

    if not questions:
        questions.append("Could you explain how your past experience aligns with the specific requirements of this role?")

    final_questions = questions[:4]

    return {
        "match_score": round(min(match_score, 1.0), 2),
        "skills_found": all_found_skills,
        "questions": final_questions
    }