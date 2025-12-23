---
id: 016
title: fix-jwt-secret-fallback
stage: misc
date: 2025-12-23
surface: agent
model: gemini-2.0-flash-exp
feature: ai-todo-chat
branch: main
user: H.P
command: the error is still same fix it...
labels: ["bugfix", "backend", "auth", "security"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - backend/app/core/security.py
 - backend/app/api/deps.py
tests:
 - none
---

## Prompt

User reported the 403 error persists.
Analysis showed that `JWT_SECRET` might be missing or inconsistent between token creation and validation, or the token is expired/invalid.
The existing code returned `None` for `SECRET_KEY` if `JWT_SECRET` was missing, which could lead to undefined behavior in JWT libraries or immediate validation failure.

## Response snapshot

1.  Modified `backend/app/core/security.py` to add a fallback `SECRET_KEY` ("unsafe_dev...") if `JWT_SECRET` is missing. This ensures the app works in dev even without `.env`.
2.  Added logging (warning) when fallback is used.
3.  Previously added detailed logging to `deps.py` (in previous turn, verified it's there).

## Outcome

- ✅ Impact: Backend is now robust against missing `JWT_SECRET` in dev.
- 🧪 Tests: User to restart and Login/Logout.
- 📁 Files: Modified `backend/app/core/security.py`.
- 🔁 Next prompts: Verify fix.
- 🧠 Reflection: Env var dependency without validation/fallback is a common source of "works on my machine" bugs.

## Evaluation notes (flywheel)

- Failure modes observed: Missing env var causing silent auth failure.
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
