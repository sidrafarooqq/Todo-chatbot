from app.models.user import User
from app.models.conversation import Conversation
from app.core.agent import client, MODEL
# from app.mcp.server import mcp  # COMMENT OUT
from app.core.prompts import SYSTEM_PROMPT
from app.core.db import async_engine
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
from sqlmodel import select
import json
import uuid
import logging

logger = logging.getLogger(__name__)

# Create async session factory
AsyncSessionLocal = async_sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False
)

async def process_chat_message(user: User, message: str) -> str:
    async with AsyncSessionLocal() as session:
        # ... (rest of your code)
        
        # 2. Prepare tools - EMPTY FOR NOW
        tools = []  # ✅ Simple fix
        
        # 3. Build message history
        # ... (rest of your code remains same)