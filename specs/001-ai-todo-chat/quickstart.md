# Quickstart: AI Todo Chatbot

## Prerequisites
- Node.js 20+
- Python 3.12+
- Docker (optional, for DB)
- Neon Project (or local Postgres)

## Backend Setup
1. `cd backend`
2. `python -m venv .venv`
3. `source .venv/bin/activate` (or Windows equivalent)
4. `pip install -r requirements.txt`
5. Set `.env`: `DATABASE_URL`, `OPENAI_API_KEY`, `SECRET_KEY`
6. `uvicorn app.main:app --reload`

## Frontend Setup
1. `cd frontend`
2. `npm install`
3. Set `.env`: `VITE_API_URL=http://localhost:8000`
4. `npm run dev`

## Testing
- Backend: `pytest`
- Frontend: `npm test`
