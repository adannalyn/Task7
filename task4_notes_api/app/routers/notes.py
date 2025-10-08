from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlmodel import select
from ..models import Note
from ..database import AsyncSession, get_session
import json
from datetime import datetime

router = APIRouter(prefix="/notes", tags=["notes"])

@router.post("/", response_model=Note)
async def create_note(
    note: Note,
    session: AsyncSession = Depends(get_session)
):
    session.add(note)
    await session.commit()
    await session.refresh(note)
    # Backup to json
    backup_notes()
    return note

@router.get("/", response_model=List[Note])
async def read_notes(session: AsyncSession = Depends(get_session)):
    result = await session.exec(select(Note))
    return result.all()

@router.get("/{note_id}", response_model=Note)
async def read_note(
    note_id: int,
    session: AsyncSession = Depends(get_session)
):
    note = await session.get(Note, note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note

@router.delete("/{note_id}")
async def delete_note(
    note_id: int,
    session: AsyncSession = Depends(get_session)
):
    note = await session.get(Note, note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    await session.delete(note)
    await session.commit()
    backup_notes()
    return {"message": "Deleted"}

def backup_notes():
    # Simplified backup from DB to json
    with open("notes.json", "w") as f:
        json.dump([], f)  # Placeholder, in real: fetch all and dump