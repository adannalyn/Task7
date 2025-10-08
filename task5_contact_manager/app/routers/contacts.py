from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlmodel import select
from ..models import Contact
from ..database import AsyncSession, get_session
from ..auth import get_current_user

router = APIRouter(prefix="/contacts", tags=["contacts"])

@router.post("/", response_model=Contact)
async def create_contact(
    contact: Contact,
    session: AsyncSession = Depends(get_session),
    current_user: str = Depends(get_current_user)
):
    contact.user_id = current_user
    session.add(contact)
    await session.commit()
    await session.refresh(contact)
    return contact

@router.get("/", response_model=List[Contact])
async def read_contacts(
    session: AsyncSession = Depends(get_session),
    current_user: str = Depends(get_current_user)
):
    result = await session.exec(select(Contact).where(Contact.user_id == current_user))
    return result.all()

@router.put("/{contact_id}", response_model=Contact)
async def update_contact(
    contact_id: int,
    contact: Contact,
    session: AsyncSession = Depends(get_session),
    current_user: str = Depends(get_current_user)
):
    db_contact = await session.get(Contact, contact_id)
    if not db_contact or db_contact.user_id != current_user:
        raise HTTPException(status_code=404, detail="Contact not found")
    for key, value in contact.dict(exclude_unset=True).items():
        setattr(db_contact, key, value)
    await session.add(db_contact)
    await session.commit()
    await session.refresh(db_contact)
    return db_contact

@router.delete("/{contact_id}")
async def delete_contact(
    contact_id: int,
    session: AsyncSession = Depends(get_session),
    current_user: str = Depends(get_current_user)
):
    contact = await session.get(Contact, contact_id)
    if not contact or contact.user_id != current_user:
        raise HTTPException(status_code=404, detail="Contact not found")
    await session.delete(contact)
    await session.commit()
    return {"message": "Deleted"}