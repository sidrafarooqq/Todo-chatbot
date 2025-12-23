from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.api import deps
from app.models.user import User
from app.services.chat_service import process_chat_message
from pydantic import BaseModel

router = APIRouter(prefix="/chat", tags=["chat"])

class ChatRequest(BaseModel):
    message: str

@router.post("")
async def chat(
    request: ChatRequest,
    current_user: User = Depends(deps.get_current_user),
):
    """
    Send a message to the AI agent.
    """
    response = await process_chat_message(current_user, request.message)
    return {"response": response}
