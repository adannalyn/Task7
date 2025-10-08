# Contact Manager API

## Setup
1. pip install -r requirements.txt
2. uvicorn app.main:app --reload

## Endpoints
- POST /token (login)
- POST /contacts/
- GET /contacts/
- PUT /contacts/{id}
- DELETE /contacts/{id}

JWT auth required.