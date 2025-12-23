from sqlmodel import Field, Relationship, Column, JSON
from app.models.base import TimestampMixin, UUIDModel
from app.models.user import User
import uuid
from typing import Optional, List, Dict

class Conversation(TimestampMixin, UUIDModel, table=True):
    __tablename__ = "conversations"
    user_id: uuid.UUID = Field(foreign_key="users.id")
    messages: List[Dict[str, str]] = Field(default=[], sa_column=Column(JSON))
    
    user: Optional[User] = Relationship()
