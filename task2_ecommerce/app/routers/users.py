from fastapi import APIRouter, Depends
from ..auth import create_access_token

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/token")
async def login(form_data: dict):  # Simplified
    if form_data.get("username") == "admin" and form_data.get("password") == "secret":
        access_token = create_access_token(data={"sub": "admin"})
        return {"access_token": access_token, "token_type": "bearer"}
    return {"error": "Invalid credentials"}