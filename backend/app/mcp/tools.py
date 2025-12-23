from app.mcp.server import mcp
from app.models.todo import Todo
from app.core.db import async_engine, get_session  # Changed to async_engine
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker  # Updated import
from sqlmodel import select
import uuid
import logging

logger = logging.getLogger(__name__)

# Create async session factory
AsyncSessionLocal = async_sessionmaker(
    bind=async_engine,  # Use async_engine here
    class_=AsyncSession,
    expire_on_commit=False
)

@mcp.tool()
async def create_todo_tool(user_id: str, title: str, description: str = None) -> str:
    """
    Create a new todo task for a specific user.
    """
    try:
        u_id = uuid.UUID(user_id)
        async with AsyncSessionLocal() as session:  # Use AsyncSessionLocal
            todo = Todo(
                user_id=u_id,
                title=title,
                description=description,
                status="pending"
            )
            session.add(todo)
            await session.commit()
            await session.refresh(todo)
            return f"Successfully created todo: {todo.title} (ID: {todo.id})"
    except Exception as e:
        logger.error(f"Error creating todo: {e}")
        return f"Error creating todo: {str(e)}"

@mcp.tool()
async def get_todos_tool(user_id: str, status: str = "all") -> str:
    """
    Retrieve todos for a specific user, optionally filtered by status (pending, completed, all).
    """
    try:
        u_id = uuid.UUID(user_id)
        async with AsyncSessionLocal() as session:  # Use AsyncSessionLocal
            statement = select(Todo).where(Todo.user_id == u_id)
            if status != "all":
                statement = statement.where(Todo.status == status)
            
            result = await session.execute(statement)
            todos = result.scalars().all()
            
            if not todos:
                return "No tasks found."
            
            todo_list = "\n".join([f"- [{t.status}] {t.title} (ID: {t.id})" for t in todos])
            return f"Your tasks:\n{todo_list}"
    except Exception as e:
        logger.error(f"Error fetching todos: {e}")
        return f"Error fetching todos: {str(e)}"

@mcp.tool()
async def update_todo_tool(todo_id: str, user_id: str, title: str = None, description: str = None, status: str = None) -> str:
    """
    Update an existing todo task. Only provided fields will be updated.
    """
    try:
        t_id = uuid.UUID(todo_id)
        u_id = uuid.UUID(user_id)
        async with AsyncSessionLocal() as session:  # Use AsyncSessionLocal
            statement = select(Todo).where(Todo.id == t_id, Todo.user_id == u_id)
            result = await session.execute(statement)
            todo = result.scalars().first()
            
            if not todo:
                return "Task not found or unauthorized."
            
            if title: todo.title = title
            if description: todo.description = description
            if status: todo.status = status
            
            session.add(todo)
            await session.commit()
            await session.refresh(todo)
            return f"Updated task: {todo.title}"
    except Exception as e:
        logger.error(f"Error updating todo: {e}")
        return f"Error updating todo: {str(e)}"

@mcp.tool()
async def mark_complete_tool(todo_id: str, user_id: str) -> str:
    """
    Mark a specific todo task as completed.
    """
    return await update_todo_tool(todo_id, user_id, status="completed")

@mcp.tool()
async def delete_todo_tool(todo_id: str, user_id: str) -> str:
    """
    Delete a specific todo task.
    """
    try:
        t_id = uuid.UUID(todo_id)
        u_id = uuid.UUID(user_id)
        async with AsyncSessionLocal() as session:  # Use AsyncSessionLocal
            statement = select(Todo).where(Todo.id == t_id, Todo.user_id == u_id)
            result = await session.execute(statement)
            todo = result.scalars().first()
            
            if not todo:
                return "Task not found or unauthorized."
            
            await session.delete(todo)
            await session.commit()
            return f"Deleted task: {todo.title}"
    except Exception as e:
        logger.error(f"Error deleting todo: {e}")
        return f"Error deleting todo: {str(e)}"