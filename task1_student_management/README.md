# Student Management System

## Setup
1. pip install -r requirements.txt
2. uvicorn app.main:app --reload

## Endpoints
- POST /students/ (auth required)
- GET /students/
- PUT /students/{id}
- DELETE /students/{id}

Auth: Basic with username/password from users.json