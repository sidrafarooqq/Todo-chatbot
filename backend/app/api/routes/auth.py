from typing import Any, Annotated
import logging
import sys
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select
from pydantic import BaseModel  # ✅ IMPORTANT: Add this line

from app.core import security
from app.core.db import get_session
from app.models.user import User, UserCreate

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/auth", tags=["auth"])

# ✅ ADD THIS MODEL
class UserLogin(BaseModel):
    email: str
    password: str

@router.post("/register", response_model=dict)
async def register(
    user_in: UserCreate,
    session: Annotated[AsyncSession, Depends(get_session)]
) -> Any:
    result = await session.execute(select(User).where(User.email == user_in.email))
    user = result.scalars().first()
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this username already exists",
        )
    user = User(
        email=user_in.email,
        hashed_password=security.get_password_hash(user_in.password),
    )
    session.add(user)
    await session.commit()
    await session.refresh(user)
    
    access_token = security.create_access_token(user.id)
    return {
        "access_token": access_token,
        "token_type": "bearer",
    }

@router.post("/login")
async def login(
    user_in: UserLogin,  # ✅ CHANGE: Use UserLogin instead of OAuth2PasswordRequestForm
    session: Annotated[AsyncSession, Depends(get_session)]
) -> Any:
    logger.info(f"LOGIN REQUEST: email='{user_in.email}'")
    
    result = await session.execute(select(User).where(User.email == user_in.email))
    user = result.scalars().first()
    
    if not user:
        logger.error(f"LOGIN FAILED: User not found for email '{user_in.email}'")
        raise HTTPException(status_code=400, detail="Incorrect email or password")
        
    logger.info(f"User found: ID={user.id}")
    
    is_valid = security.verify_password(user_in.password, user.hashed_password)
    logger.info(f"Password verification result: {is_valid}")
    
    if not is_valid:
        logger.error("LOGIN FAILED: Password mismatch")
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    
    logger.info("LOGIN SUCCESS")
    access_token = security.create_access_token(user.id)
    return {
        "access_token": access_token,
        "token_type": "bearer",
    }