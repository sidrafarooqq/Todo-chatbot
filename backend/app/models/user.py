from typing import Optional, List
from sqlmodel import Field, Relationship, SQLModel
from app.models.base import UUIDModel
import uuid

class User(UUIDModel, table=True):
    __tablename__ = "users"

    email: str = Field(unique=True, index=True)
    name: Optional[str] = None
    hashed_password: str

    todos: List["Todo"] = Relationship(back_populates="user")

class UserCreate(SQLModel):
    email: str
    password: str
    name: Optional[str] = None

class UserRead(SQLModel):
    id: uuid.UUID
    email: str
    name: Optional[str]

from app.models.todo import Todo # Circular import handled by string in Relationship