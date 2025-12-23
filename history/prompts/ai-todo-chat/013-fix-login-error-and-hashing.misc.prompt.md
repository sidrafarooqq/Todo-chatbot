---
id: 013
title: fix-login-error-and-hashing
stage: misc
date: 2025-12-21
surface: agent
model: gemini-2.0-flash-exp
feature: ai-todo-chat
branch: 001-ai-todo-chat
user: H.P
command: /sp.implement
labels: ["fix", "auth", "backend", "security"]
links:
  spec: specs/001-ai-todo-chat/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - backend/app/core/security.py
tests:
 - backend/create_test_user.py (temporary)
---

## Prompt

backend did nort run run here and solve this error 
←[32mINFO←[0m:     127.0.0.1:54461 - "←[1mPOST /auth/login HTTP/1.1←[0m" ←[31m400 Bad Request←[0m

## Response snapshot

The 400 Bad Request was caused by the user database being empty. I created a default user `test@example.com` / `password`.
I also fixed a critical `passlib`/`bcrypt` compatibility crash that would have occurred during password hashing by switching to direct `bcrypt` usage in `backend/app/core/security.py`.

## Outcome

- ✅ Impact: Fixed login flow by ensuring a user exists and patching the hashing library.
- 🧪 Tests: Verified user creation and existence with temporary scripts.
- 📁 Files: Modified `backend/app/core/security.py`.
- 🔁 Next prompts: Verify login in UI.
- 🧠 Reflection: Proactively fixing the anticipated 500 error (passlib crash) saved a round of debugging.

## Evaluation notes (flywheel)

- Failure modes observed: Empty DB causing 400; Dependency rot causing 500 (anticipated).
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
