---
id: 003
title: Implementation Plan
stage: plan
date: 2025-12-20
surface: agent
model: gemini
feature: ai-todo-chat
branch: 001-ai-todo-chat
user: user
command: /sp.plan
labels: ["plan", "architecture", "setup"]
links:
  spec: specs/001-ai-todo-chat/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-ai-todo-chat/plan.md
 - specs/001-ai-todo-chat/research.md
 - specs/001-ai-todo-chat/data-model.md
 - specs/001-ai-todo-chat/quickstart.md
 - specs/001-ai-todo-chat/contracts/openapi.yaml
tests:
 - (none)
---

## Prompt

/sp.plan 
Create detailed technical implementation plan for the AI Todo Chatbot:

ARCHITECTURE OVERVIEW:
[User Browser]
↓ (HTTPS)
[OpenAI ChatKit Frontend]
↓ (REST API)
[FastAPI Backend]
↓ (Function Calls)
[OpenAI Agents SDK]
↓ (MCP Protocol)
[MCP Server - Todo Tools]
↓ (SQLModel ORM)
[Neon PostgreSQL Database]

COMPONENT BREAKDOWN:

1. DATABASE LAYER (SQLModel + Neon):
   - Setup Neon serverless PostgreSQL instance
   - Define SQLModel models:
     * User model (id, email, hashed_password, created_at)
     * Todo model (id, user_id FK, title, description, status, created_at, updated_at)
     * Conversation model (id, user_id FK, messages, created_at, updated_at)
   - Create database initialization script
   - Configure connection pooling

2. MCP SERVER (Official MCP SDK):
   - Create standalone MCP server Python application
   - Implement MCP tools as server methods:
     * create_todo_tool(user_id: int, title: str, description: str = "")
     * get_todos_tool(user_id: int, status: str = "all")
     * update_todo_tool(todo_id: int, user_id: int, title: str = None, description: str = None, status: str = None)
     * delete_todo_tool(todo_id: int, user_id: int)
     * mark_complete_tool(todo_id: int, user_id: int)
   - Each tool queries DB, performs operation, returns result
   - Implement tool parameter validation
   - Add error handling and logging

3. BACKEND API (FastAPI):
   - Setup FastAPI application with CORS
   - Implement authentication endpoints:
     * POST /auth/register (hash password, create user)
     * POST /auth/login (verify credentials, return token/session)
   - Implement chat endpoint:
     * POST /chat (receives user message + user_id)
     * Loads conversation history from DB
     * Calls OpenAI Agents SDK with message + history
     * Agent uses MCP tools to execute operations
     * Saves updated conversation to DB
     * Returns agent response
   - Implement fallback REST endpoint:
     * GET /todos (direct DB query for dashboard view)
   - Configure Better Auth integration
   - Add middleware for authentication

4. AI AGENT LAYER (OpenAI Agents SDK):
   - Initialize OpenAI Agents SDK client
   - Configure agent with system prompt:
     * "You are a helpful todo assistant. Help users manage tasks through conversation."
     * "Use the available MCP tools to create, read, update, and delete todos."
     * "Be conversational and friendly. Ask for clarification when needed."
   - Register MCP tools with agent
   - Implement conversation flow:
     * Parse user intent
     * Select appropriate tool(s)
     * Execute tool calls
     * Format response naturally
   - Handle multi-turn conversations with context

5. FRONTEND (OpenAI ChatKit):
   - Setup React application with OpenAI ChatKit
   - Implement authentication UI:
     * Login form
     * Registration form
     * Session management
   - Implement chat interface:
     * Message input
     * Conversation display
     * Loading states
     * Error handling
   - Configure ChatKit to call FastAPI backend
   - Add responsive design

IMPLEMENTATION SEQUENCE:
Phase 1: Database + Models (SQLModel setup, migrations)
Phase 2: MCP Server (Tool implementation, DB integration)
Phase 3: FastAPI Backend (Auth + Chat endpoint)
Phase 4: AI Agent Integration (OpenAI SDK + MCP tools)
Phase 5: Frontend (ChatKit + Auth UI)
Phase 6: Integration Testing

CONFIGURATION & DEPLOYMENT:
- Environment variables (.env file):
  * DATABASE_URL (Neon PostgreSQL)
  * OPENAI_API_KEY
  * MCP_SERVER_URL
  * JWT_SECRET (for Better Auth)
  * CORS_ORIGINS
- Docker setup for MCP server and FastAPI
- Deployment strategy for serverless backend

TESTING STRATEGY:
- Unit tests for MCP tools
- Integration tests for API endpoints
- E2E tests for conversation flows
- Test conversations:
  * "Add buy milk to my todos"
  * "Show me all my tasks"
  * "Mark milk as done"
  * "Delete completed tasks"

## Response snapshot

Created implementation plan, research, data model, contracts, and quickstart guide.

## Outcome

- ✅ Impact: Generated comprehensive implementation plan and design artifacts.
- 🧪 Tests: N/A
- 📁 Files: Created 5 design/doc files.
- 🔁 Next prompts: Run /sp.tasks to generate tasks.
- 🧠 Reflection: Plan generated successfully using user's detailed input.

## Evaluation notes (flywheel)

- Failure modes observed: N/A
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
