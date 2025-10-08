from typing import Optional
from sqlmodel import SQLModel, Field, Relationship

class Contact(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str
    phone: str
    user_id: str  # Foreign key, but simple str for ownership