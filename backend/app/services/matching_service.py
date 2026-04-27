import re

KNOWN_SKILLS = {
    "python", "java", "javascript", "typescript", "c++", "c#", "ruby", "go",
    "angular", "react", "vue", "fastapi", "django", "spring",
    "sql", "nosql", "mongodb", "postgresql", "docker", "kubernetes",
    "teamwork", "communication", "leadership", "agile", "scrum", "problem solving"
}

def extract_skills(text: str) -> list[str]:
    text = text.lower()
    words = set(re.findall(r'\b\w+\b', text))
    return list(KNOWN_SKILLS.intersection(words))

def analyse_data(resume_text: str, job_text: str) -> dict:
    if not resume_text.strip() or not job_text.strip():
        raise ValueError("Resume and Job description cannot be empty.")

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)

    if not job_skills:
        match_score = 0.0
        relevant_skills_found = resume_skills
    else:
        relevant_skills_found = [skill for skill in resume_skills if skill in job_skills]
        match_score = len(relevant_skills_found) / len(job_skills)

    questions = [
        f"In your CV, you mentioned experience with {skill.capitalize()}. Can you describe a specific project where you used it effectively?"
        for skill in relevant_skills_found
    ]
    
    if not questions:
        questions.append("Could you tell us how your past experience aligns with the requirements of this specific role?")

    return {
        "match_score": match_score,
        "skills_found": relevant_skills_found,
        "questions": questions
    }