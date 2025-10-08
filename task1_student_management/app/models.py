from typing import Optional, List
from sqlmodel import SQLModel, Field
from datetime import datetime

class Student(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    age: int
    email: str
    grades: str  # JSON string for simplicity

class User(SQLModel, table=False):
    username: str
    password: str  # In production, hash this