from typing import Optional
from sqlmodel import Field, Relationship, SQLModel
from app.models.base import UUIDModel
import uuid

class Todo(UUIDModel, table=True):
    __tablename__ = "todos"

    title: str
    description: Optional[str] = None
    status: str = Field(default="pending")
    user_id: uuid.UUID = Field(foreign_key="users.id")

    user: Optional["User"] = Relationship(back_populates="todos")

class TodoCreate(SQLModel):
    title: str
    description: Optional[str] = None

class TodoUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None

class TodoRead(SQLModel):
    id: uuid.UUID
    title: str
    description: Optional[str]
    status: str
    user_id: uuid.UUID

from app.models.user import User