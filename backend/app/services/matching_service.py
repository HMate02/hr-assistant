def analyse_data(data):
    resume = data.resume.lower()

    skills = ["python", "java", "teamwork"]
    found = [s for s in skills if s in resume]

    return {
        "skills": found,
        "match_score": len(found) / len(skills)
    }