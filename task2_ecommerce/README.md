# E-Commerce API

## Setup
1. pip install -r requirements.txt
2. uvicorn app.main:app --reload

## Endpoints
- POST /admin/products/ (JWT admin)
- GET /products/
- POST /cart/add/
- POST /cart/checkout/
- POST /users/token

Use JWT for auth.