# Job Application Tracker

## Setup
1. pip install -r requirements.txt
2. uvicorn app.main:app --reload

## Endpoints
- POST /applications/
- GET /applications/?status=pending
- GET /applications/search?status=pending

Auth required with basic token.