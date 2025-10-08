from typing import Optional
from sqlmodel import SQLModel, Field
from datetime import date

class JobApplication(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    company: str
    position: str
    status: str
    date_applied: date
    user_id: str  # For ownership