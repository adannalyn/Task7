from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer

security = HTTPBearer()

users = {"user1": "secret"}  # Simple

async def get_current_user(token: str = Depends(security)):
    if token.credentials not in users:
        raise HTTPException(status_code=401, detail="Invalid token")
    return token.credentials