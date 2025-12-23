---
id: 001
title: conversational-todo-ai-constitution
stage: constitution
date: 2025-12-20
surface: agent
model: gemini-2.0-flash-exp
feature: none
branch: main
user: user
command: /sp.constitution
labels: ["constitution", "setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

/sp.constitution /speckit.constitution

Create project constitution for an AI-powered conversational todo management system with the following principles:

PROJECT OVERVIEW:
- AI chatbot interface for managing todos through natural language
- Built using MCP (Model Context Protocol) server architecture
- Follows agentic development workflow (no manual coding)

CORE PRINCIPLES:
1. Stateless Architecture: All endpoints must be stateless with state persisted to database
2. MCP-First Design: All task operations exposed as MCP tools
3. Conversational Interface: Natural language interaction for all todo operations
4. Clean Separation: Frontend (OpenAI ChatKit) → Backend API (FastAPI) → MCP Server → Database
5. Agent-Driven: OpenAI Agents SDK orchestrates MCP tools for task management

TECHNOLOGY CONSTRAINTS:
- Frontend: OpenAI ChatKit (React-based)
- Backend: Python FastAPI
- AI Framework: OpenAI Agents SDK
- MCP Server: Official MCP SDK (Python)
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth

DEVELOPMENT RULES:
- Use Claude Code and Spec-Kit Plus exclusively
- No manual coding permitted
- All implementations must follow: Spec → Plan → Tasks → Implement workflow
- Code must be production-ready, well-documented, and type-safe
- Database schemas must use SQLModel with proper relationships
- All MCP tools must be stateless and database-backed
- API endpoints must handle errors gracefully with proper status codes

QUALITY STANDARDS:
- Type hints required for all Python code
- Comprehensive error handling
- RESTful API design principles
- Secure authentication flow
- Scalable database design
- Clear separation of concerns

## Response snapshot

Created project constitution for conversational-todo-ai with 5 core principles.

## Outcome

- ✅ Impact: Constitution ratified version 1.0.0
- 🧪 Tests: None
- 📁 Files: Updated constitution.md
- 🔁 Next prompts: /sp.plan
- 🧠 Reflection: Initial constitution setup.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): default
- Next experiment (smallest change to try): none
