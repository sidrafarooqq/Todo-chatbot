# Tasks: AI Todo Chatbot

**Branch**: `001-ai-todo-chat` | **Spec**: [specs/001-ai-todo-chat/spec.md](specs/001-ai-todo-chat/spec.md)

## Implementation Strategy

We will implement the system in vertical slices driven by User Stories, after a shared setup phase.
1. **Infrastructure**: Setup DB, Backend, and Frontend shells.
2. **Auth**: Complete user management flow (US1).
3. **Core Chat**: Create and List todos via Agent (US2, US3).
4. **Advanced Chat**: Update/Delete and Context (US4, US5).
5. **Polish**: Final styling and deployment prep.

## Dependencies

- **Phase 1 & 2** are blocking for all subsequent phases.
- **Phase 3 (Auth)** is blocking for accessing Todo features.
- **Phase 4 (Create)** sets up the core Todo model needed by later phases.
- **Phase 5, 6, 7** extend the core functionality.

## Phase 1: Setup

*Goal: Initialize project structure and environment.*

- [x] T001 Create backend project structure (api, core, models, services) in `backend/`
- [x] T002 [P] Create frontend React project structure in `frontend/`
- [x] T003 Setup Python environment (poetry or pip) and install dependencies (FastAPI, SQLModel, mcp, openai, asyncpg) in `backend/pyproject.toml`
- [x] T004 [P] Install frontend dependencies (openai-chatkit, react-router-dom) in `frontend/package.json`
- [x] T005 Setup `.env` configuration (DATABASE_URL, OPENAI_API_KEY, JWT_SECRET) in `backend/.env`
- [x] T006 Setup Neon PostgreSQL database and verify connection in `backend/app/core/db.py`

## Phase 2: Foundational

*Goal: Core technical plumbing required by all stories.*

- [x] T007 Implement Database connection manager with pooling in `backend/app/core/db.py`
- [x] T008 Implement basic CORS and Middleware configuration in `backend/app/main.py`
- [x] T009 Initialize OpenAI Agent Client in `backend/app/core/agent.py`
- [x] T010 Create MCP Server registry/app structure in `backend/app/mcp/server.py`
- [x] T011 Create Base SQLModel definitions (mixin for timestamps) in `backend/app/models/base.py`

## Phase 3: User Authentication (US1)

*Goal: Users can register and login securely.*
*Test: Register new user -> Get Token -> Access protected route.*

- [x] T012 [P] [US1] Create User model in `backend/app/models/user.py`
- [x] T013 [US1] Implement password hashing and verification utils in `backend/app/core/security.py`
- [x] T014 [US1] Create JWT token generation and validation logic in `backend/app/core/security.py`
- [x] T015 [US1] Implement `get_current_user` dependency for protected routes in `backend/app/api/deps.py`
- [x] T016 [US1] Implement POST `/auth/register` endpoint in `backend/app/api/routes/auth.py`
- [x] T017 [US1] Implement POST `/auth/login` endpoint in `backend/app/api/routes/auth.py`
- [x] T018 [P] [US1] Create Auth context/provider in `frontend/src/context/AuthContext.tsx`
- [x] T019 [P] [US1] Create Login form component in `frontend/src/components/auth/LoginForm.tsx`
- [x] T020 [P] [US1] Create Register form component in `frontend/src/components/auth/RegisterForm.tsx`
- [x] T021 [US1] Implement Protected Route wrapper in `frontend/src/components/auth/ProtectedRoute.tsx`

## Phase 4: Natural Language Task Creation (US2)

*Goal: Users can create todos via chat.*
*Test: Send "Add buy milk" -> Verify Todo created in DB.*

- [x] T022 [US2] Create Todo model in `backend/app/models/todo.py`
- [x] T023 [US2] Create database migration/init script for Todo table in `backend/app/core/db_init.py`
- [x] T024 [US2] Implement `create_todo_tool` logic with DB insert in `backend/app/mcp/tools.py`
- [x] T025 [US2] Register `create_todo_tool` with MCP server/Agent in `backend/app/mcp/registry.py`
- [x] T026 [US2] Implement POST `/chat` endpoint receiving message & user_id in `backend/app/api/routes/chat.py`
- [x] T027 [US2] Integrate OpenAI Agent execution (call agent -> get tool calls -> execute -> return response) in `backend/app/services/chat_service.py`
- [x] T028 [P] [US2] Setup ChatKit provider and basic UI layout in `frontend/src/pages/ChatPage.tsx`
- [x] T029 [US2] Connect ChatKit to `/chat` endpoint in `frontend/src/services/api.ts`

## Phase 5: Conversational Task Retrieval (US3)

*Goal: Users can ask for their list.*
*Test: "Show my tasks" -> Returns list in chat.*

- [x] T030 [US3] Implement `get_todos_tool` with status filtering logic in `backend/app/mcp/tools.py`
- [x] T031 [US3] Register `get_todos_tool` with MCP server/Agent in `backend/app/mcp/registry.py`
- [x] T032 [US3] Implement fallback GET `/todos` endpoint in `backend/app/api/routes/todos.py`
- [x] T033 [US3] Update Chat UI to render markdown/list responses nicely in `frontend/src/components/chat/MessageBubble.tsx`

## Phase 6: Conversational Task Updates (US4)

*Goal: Users can update/delete tasks.*
*Test: "Mark milk done" -> DB status updates.*

- [x] T034 [US4] Implement `update_todo_tool` (partial updates) in `backend/app/mcp/tools.py`
- [x] T035 [US4] Implement `mark_complete_tool` in `backend/app/mcp/tools.py`
- [x] T036 [US4] Implement `delete_todo_tool` in `backend/app/mcp/tools.py`
- [x] T037 [US4] Register new tools with MCP server/Agent in `backend/app/mcp/registry.py`

## Phase 7: Context Aware Interactions (US5)

*Goal: Multi-turn context.*
*Test: "Add milk", "Delete it" -> Deletes milk.*

- [x] T038 [US5] Create Conversation model in `backend/app/models/conversation.py`
- [x] T039 [US5] Update `/chat` endpoint to load recent conversation history from DB in `backend/app/services/chat_service.py`
- [x] T040 [US5] Update `/chat` endpoint to append new messages to history and save in `backend/app/services/chat_service.py`
- [x] T041 [US5] Configure Agent system prompt to prioritize context awareness in `backend/app/core/prompts.py`

## Phase 8: Polish & Testing

*Goal: Production readiness.*

- [x] T042 Add error handling and input validation for all MCP tools in `backend/app/mcp/tools.py`
- [x] T043 Add loading states and error toasts in Frontend in `frontend/src/App.tsx`
- [x] T044 Implement responsive styling for mobile view in `frontend/src/index.css`
- [x] T045 Write manual testing guide/checklist in `TESTING.md`
