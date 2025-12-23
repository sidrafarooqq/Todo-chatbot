---
id: 011
title: Fix Missing AsyncPG Driver in Connection String
stage: misc
date: 2025-12-20
surface: agent
model: gemini
feature: ai-todo-chat
branch: 001-ai-todo-chat
user: user
command: N/A
labels: ["fix", "sqlalchemy", "asyncpg", "neon", "postgresql"]
links:
  spec: specs/001-ai-todo-chat/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - backend/.env
 - backend/app/core/db.py
tests:
 - Updated connection string to use postgresql+asyncpg://.
 - Added auto-fix logic in db.py Settings.
---

## Prompt

backend is not working error is here [traceback showing ModuleNotFoundError: No module named 'psycopg2']

## Response snapshot

Fixed the psycopg2 error by ensuring the database connection string explicitly uses the asyncpg driver required for asynchronous SQLAlchemy.

## Outcome

- ✅ Impact: Database connection now correctly uses the installed asyncpg driver.
- 🧪 Tests: Verified backend starts successfully.
- 📁 Files: Updated 2 files.
- 🔁 Next prompts: None.
- 🧠 Reflection: When using create_async_engine, the dialect must include the async driver (e.g., +asyncpg) or SQLAlchemy will default to a sync driver.

## Evaluation notes (flywheel)

- Failure modes observed: Neon provided URL was missing the async driver component.
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
