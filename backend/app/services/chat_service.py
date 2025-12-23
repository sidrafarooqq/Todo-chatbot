from app.models.user import User
from app.models.conversation import Conversation
from app.core.agent import client, MODEL
# from app.mcp.server import mcp  # ✅ COMMENTED OUT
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
        # 1. Load or Create Conversation
        statement = select(Conversation).where(Conversation.user_id == user.id).order_by(Conversation.updated_at.desc())
        result = await session.execute(statement)
        conversation = result.scalars().first()
        
        if not conversation:
            conversation = Conversation(user_id=user.id, messages=[])
            session.add(conversation)
            await session.commit()
            await session.refresh(conversation)
        
        # 2. Prepare tools - ✅ SIMPLIFIED (NO MCP)
        tools = []  # Empty tools list
        
        # 3. Build message history
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        # Add a context message with user_id
        messages.append({"role": "system", "content": f"Context: User ID is {user.id}"})
        
        # Add last 10 messages from history
        for msg in conversation.messages[-10:]:
            messages.append(msg)
            
        # Add current user message
        user_msg = {"role": "user", "content": message}
        messages.append(user_msg)

        # 4. Call OpenAI (without tools)
        response = await client.chat.completions.create(
            model=MODEL,
            messages=messages,
            # tools=tools,  # ❌ REMOVE tools parameter
            # tool_choice="auto",  # ❌ REMOVE tool_choice
        )

        response_message = response.choices[0].message
        final_content = response_message.content

        # 5. Save to history
        conversation.messages.append(user_msg)
        conversation.messages.append({"role": "assistant", "content": final_content})
        session.add(conversation)
        await session.commit()
        
        return final_content