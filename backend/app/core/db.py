import os
from sqlmodel import SQLModel
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from typing import AsyncGenerator

# Load DATABASE_URL from .env - WITHOUT ?sslmode=require in URL
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+asyncpg://default:9VWYQ1XGsiCK@ep-young-pond-a4mh3v6h-pooler.us-east-1.aws.neon.tech/verceldb"
)  # 🚨 IMPORTANT: Remove ?sslmode=require from here

# Create async engine with SSL
async_engine = create_async_engine(
    DATABASE_URL,  # Yahan pe normal URL without sslmode
    echo=True,
    connect_args={
        "ssl": "require"  # 🎯 Yeh line add karein
    },
     pool_size=5,  # ✅ Connection pool add karein
    max_overflow=10,
    pool_recycle=300,  # Recycle connections every 5 minutes
    pool_pre_ping=True,
)

# Create async session factory
AsyncSessionLocal = async_sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# For backward compatibility
engine = async_engine  # Simple fix for tools.py and chat_service.py

# Dependency for FastAPI
async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()  # ✅ Explicit close

# Initialize database (create tables)
async def init_db():
    # Import your models
    import app.models.user
    import app.models.todo
    
    async with async_engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)