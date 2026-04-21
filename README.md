# HR Assistant – AI-Based Resume Analysis Tool

## Project Overview

HR Assistant is a web-based application designed to help HR professionals evaluate candidates more efficiently. The system analyzes resumes and compares them to job descriptions to provide insights such as skill matching and interview question suggestions.

---

## Features (MVP)

* Input resume and job description
* Extract relevant skills
* Calculate candidate–job match score
* Generate interview questions
* Display results in a user-friendly interface

---

## Tech Stack

* **Frontend:** Angular
* **Backend:** FastAPI (Python)
* **Communication:** REST API

---

## Installation & Setup

### Prerequisites:

* Python 3.10+
* Node.js 18 or 20 (LTS)
* Angular CLI

Install Angular CLI:

```
npm install -g @angular/cli
```

---

## Backend Setup

```
cd backend
python -m venv venv
venv\Scripts\activate   # Windows

pip install -r requirements.txt

uvicorn app.main:app --reload
```

Backend runs at:

```
http://127.0.0.1:8000
```

Swagger docs:

```
http://127.0.0.1:8000/docs
```

---

## Frontend Setup

```
cd frontend/hr_assistant_ui
npm install
ng serve -o
```

Frontend runs at:

```
http://localhost:4200
```

---

## How It Works

1. User inputs resume and job description
2. Frontend sends data to backend
3. Backend processes:

   * Skill extraction
   * Match scoring
   * Question generation
4. Results are returned and displayed

---

## Current Status

* ✅ Core MVP implemented
* ✅ Frontend–backend integration working
* 🔄 Improvements in progress (UI, smarter matching, PDF support)

---

## Future Improvements

* Advanced NLP-based matching
* PDF resume upload
* Improved UI/UX
* More accurate interview question generation

---

## License

This project is for academic purposes.