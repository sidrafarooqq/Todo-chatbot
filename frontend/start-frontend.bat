@echo off
REM Frontend Startup Script for AI Todo Chatbot
REM This script starts the Vite development server

echo.
echo ========================================
echo AI Todo Chatbot - Frontend Startup
echo ========================================
echo.

REM Navigate to frontend directory
cd /d c:\Users\H.P\phase3\frontend

REM Check if node_modules exists
if not exist node_modules (
    echo Installing npm dependencies...
    call npm install
    echo.
)

REM Start the development server
echo Starting Vite development server on http://localhost:5173
echo Press Ctrl+C to stop the server
echo.
call npm run dev

pause
