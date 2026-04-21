from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class InputData(BaseModel):
    resume: str
    job: str

@app.get("/")
def root():
    return {"message": "HR Assistant API running"}

@app.post("/analyse")
def analyse(data: InputData):
    resume = data.resume.lower()
    job = data.job.lower()

    skills = ["python", "java", "teamwork", "communication"]
    found_skills = [s for s in skills if s in resume]

    match_score = len(found_skills) / len(skills)

    questions = [
        f"Can you explain your experience with {skill}?"
        for skill in found_skills
    ]

    return {
        "match_score": match_score,
        "skills_found": found_skills,
        "questions": questions
    }