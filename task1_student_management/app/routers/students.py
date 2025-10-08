from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import select
from typing import List

from ..models import Student
from ..database import get_session
from ..auth import get_current_user
from ..database import AsyncSession

router = APIRouter(prefix="/students", tags=["students"])

@router.post("/", response_model=Student)
async def create_student(
    student: Student,
    session: AsyncSession = Depends(get_session),
    current_user: str = Depends(get_current_user)
):
    session.add(student)
    await session.commit()
    await session.refresh(student)
    return student

@router.get("/", response_model=List[Student])
async def read_students(
    session: AsyncSession = Depends(get_session),
    current_user: str = Depends(get_current_user)
):
    result = await session.exec(select(Student))
    return result.all()

@router.put("/{student_id}", response_model=Student)
async def update_student(
    student_id: int,
    student: Student,
    session: AsyncSession = Depends(get_session),
    current_user: str = Depends(get_current_user)
):
    db_student = await session.get(Student, student_id)
    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")
    student_data = student.dict(exclude_unset=True)
    for key, value in student_data.items():
        setattr(db_student, key, value)
    await session.add(db_student)
    await session.commit()
    await session.refresh(db_student)
    return db_student

@router.delete("/{student_id}")
async def delete_student(
    student_id: int,
    session: AsyncSession = Depends(get_session),
    current_user: str = Depends(get_current_user)
):
    student = await session.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    await session.delete(student)
    await session.commit()
    return {"message": "Deleted"}