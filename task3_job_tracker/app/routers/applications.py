from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
from sqlmodel import select
from ..models import JobApplication
from ..database import AsyncSession, get_session
from ..auth import get_current_user
from datetime import date

router = APIRouter(prefix="/applications", tags=["applications"])

@router.post("/", response_model=JobApplication)
async def create_application(
    app: JobApplication,
    session: AsyncSession = Depends(get_session),
    current_user: str = Depends(get_current_user)
):
    app.user_id = current_user
    session.add(app)
    await session.commit()
    await session.refresh(app)
    return app

@router.get("/", response_model=List[JobApplication])
async def read_applications(
    status: Optional[str] = Query(None),
    session: AsyncSession = Depends(get_session),
    current_user: str = Depends(get_current_user)
):
    query = select(JobApplication).where(JobApplication.user_id == current_user)
    if status:
        query = query.where(JobApplication.status == status)
    result = await session.exec(query)
    return result.all()

# Error handling example in endpoint if needed
@router.get("/search")
async def search(status: str = Query(..., description="Status filter")):
    if status not in ["pending", "applied", "rejected"]:
        raise HTTPException(status_code=400, detail="Invalid status")
    # Implementation similar to above
    return {"status": status}