@echo off
REM Backend Startup Script for AI Todo Chatbot
REM This script starts the FastAPI backend server

echo.
echo ========================================
echo AI Todo Chatbot - Backend Startup
echo ========================================
echo.

REM Navigate to backend directory
cd /d c:\Users\H.P\phase3\backend

REM Check if virtual environment exists
if not exist .venv (
    echo Creating virtual environment...
    python -m venv .venv
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat
echo.

REM Install dependencies
echo Installing dependencies...
pip install -e .
echo.

REM Check if .env file exists
if not exist .env (
    echo.
    echo WARNING: .env file not found!
    echo Creating default .env file...
    (
        echo DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/todo_db
        echo OPENAI_API_KEY=sk-placeholder
        echo JWT_SECRET=supersecretkey
        echo MCP_SERVER_URL=http://localhost:8000/mcp
    ) > .env
    echo.
    echo NOTE: Update .env with your actual database URL and API keys
    echo.
)

REM Start the backend server
echo Starting FastAPI server on http://localhost:8000
echo Press Ctrl+C to stop the server
echo.
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

pause
