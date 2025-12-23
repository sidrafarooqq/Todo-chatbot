from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select
from app.api import deps
from app.models.user import User
from app.models.todo import Todo, TodoRead
from app.core.db import get_session
from typing import List

router = APIRouter(prefix="/todos", tags=["todos"])

@router.get("", response_model=List[TodoRead])
async def get_user_todos(
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(deps.get_current_user),
):
    """
    Get all todos for the current user.
    """
    statement = select(Todo).where(Todo.user_id == current_user.id)
    result = await session.execute(statement)
    return result.scalars().all()
