# AI Todo Chatbot - Setup & Running Guide

## Prerequisites
- Python 3.12+
- Node.js 18+
- npm
- PostgreSQL (or compatible database)

## Quick Start

### Option 1: Using Batch Scripts (Windows)

#### Backend:
```bash
cd c:\Users\H.P\phase3\backend
start-backend.bat
```

#### Frontend:
```bash
cd c:\Users\H.P\phase3\frontend
start-frontend.bat
```

---

### Option 2: Manual Setup

#### Backend Setup & Running:

```bash
# Navigate to backend directory (IMPORTANT!)
cd c:\Users\H.P\phase3\backend

# Create virtual environment (if not exists)
python -m venv .venv

# Activate virtual environment
.venv\Scripts\activate

# Install dependencies
pip install -e .

# Run the server
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Backend will be available at:** `http://localhost:8000`
**API Documentation:** `http://localhost:8000/docs`

#### Frontend Setup & Running:

```bash
# Navigate to frontend directory
cd c:\Users\H.P\phase3\frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

**Frontend will be available at:** `http://localhost:5173`

---

## Configuration

### Backend (.env file)

Located at: `c:\Users\H.P\phase3\backend\.env`

```
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/todo_db
OPENAI_API_KEY=sk-your-key-here
JWT_SECRET=your-secret-key-here
MCP_SERVER_URL=http://localhost:8000/mcp
```

**Important:** Update these values with your actual credentials:
- `DATABASE_URL`: Your PostgreSQL connection string
- `OPENAI_API_KEY`: Your OpenAI API key (if using OpenAI)
- `JWT_SECRET`: A strong secret for JWT tokens

---

## Directory Structure

```
c:\Users\H.P\phase3\
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   ├── deps.py
│   │   │   └── routes/
│   │   │       ├── __init__.py
│   │   │       ├── auth.py
│   │   │       ├── chat.py
│   │   │       └── todos.py
│   │   ├── core/
│   │   │   ├── __init__.py
│   │   │   ├── db.py
│   │   │   ├── security.py
│   │   │   └── prompts.py
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── base.py
│   │   │   ├── user.py
│   │   │   ├── conversation.py
│   │   │   └── todo.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   └── chat_service.py
│   │   └── mcp/
│   │       ├── __init__.py
│   │       ├── server.py
│   │       └── tools.py
│   ├── .env
│   ├── pyproject.toml
│   ├── start-backend.bat
│   └── tests/
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   └── auth/
│   │   │       ├── LoginForm.tsx
│   │   │       ├── RegisterForm.tsx
│   │   │       └── ProtectedRoute.tsx
│   │   ├── context/
│   │   │   └── AuthContext.tsx
│   │   ├── pages/
│   │   │   └── ChatPage.tsx
│   │   ├── services/
│   │   │   └── api.ts
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   ├── index.css
│   │   └── vite-env.d.ts
│   ├── package.json
│   ├── vite.config.ts
│   ├── tsconfig.json
│   ├── start-frontend.bat
│   └── index.html
```

---

## Common Issues & Solutions

### 1. ModuleNotFoundError: No module named 'app'

**Solution:** Make sure you're in the correct directory before running the server:
```bash
cd c:\Users\H.P\phase3\backend
python -m uvicorn app.main:app --reload
```

### 2. Database Connection Error

**Solution:** 
- Ensure PostgreSQL is running
- Check your DATABASE_URL in `.env`
- Verify database credentials are correct

### 3. CORS Errors

**Solution:** Backend CORS is configured for:
- `http://localhost:5173` (Vite default)
- `http://localhost:3000`

If using a different port, add it to [app/main.py](app/main.py#L24)

### 4. JWT Secret Not Found

**Solution:** Ensure `JWT_SECRET` is set in `.env` file

### 5. npm dependencies not found

**Solution:**
```bash
cd c:\Users\H.P\phase3\frontend
npm install
```

---

## API Endpoints

### Authentication
- `POST /api/auth/register` - Create new account
- `POST /api/auth/login` - Sign in with credentials

### Chat
- `POST /api/chat` - Send message to AI chatbot

### Todos
- `GET /api/todos` - Get all todos
- `POST /api/todos` - Create new todo
- `PUT /api/todos/{id}` - Update todo
- `DELETE /api/todos/{id}` - Delete todo

---

## Development Workflow

1. **Start Backend:**
   ```bash
   cd c:\Users\H.P\phase3\backend
   .venv\Scripts\activate
   python -m uvicorn app.main:app --reload
   ```

2. **Start Frontend:** (in another terminal)
   ```bash
   cd c:\Users\H.P\phase3\frontend
   npm run dev
   ```

3. **Access Application:**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

4. **Sign Up/Sign In:**
   - Click "Register" to create a new account
   - Or click "Sign In" if you already have an account
   - After authentication, you'll be redirected to the chat page

---

## Troubleshooting

### Activate Virtual Environment Issues on Windows

If you get an error when running `.venv\Scripts\activate`, use:
```bash
.venv\Scripts\activate.bat
```

Or in PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

### Port Already in Use

If port 8000 (backend) or 5173 (frontend) is already in use:

**Backend:**
```bash
python -m uvicorn app.main:app --reload --port 8001
```

**Frontend:** Update [vite.config.ts](vite.config.ts) port configuration

---

## Support

For issues or questions, check the error messages carefully - they usually indicate what's missing or misconfigured.
