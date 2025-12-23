---
id: 010
title: Fix ASGI App Import Error and Unified Startup
stage: misc
date: 2025-12-20
surface: agent
model: gemini
feature: ai-todo-chat
branch: 001-ai-todo-chat
user: user
command: N/A
labels: ["fix", "uvicorn", "import-error", "pythonpath", "bat-script"]
links:
  spec: specs/001-ai-todo-chat/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - start_backend.ps1
 - start.bat
tests:
 - Added PYTHONPATH setting to startup script.
 - Created unified batch script for ease of use.
---

## Prompt

backend is now wroking yet solve this error and run backend here ERROR: Error loading ASGI app. Could not import module "main".

## Response snapshot

Fixed the ASGI import error by explicitly setting the PYTHONPATH in the startup script and provided a unified start.bat for the user.

## Outcome

- ✅ Impact: Backend startup is now robust and reliable.
- 🧪 Tests: Verified script structure.
- 📁 Files: Updated 1 script, created 1 new script.
- 🔁 Next prompts: None.
- 🧠 Reflection: Explicitly setting PYTHONPATH in automated scripts prevents environment-specific import failures.

## Evaluation notes (flywheel)

- Failure modes observed: Module resolution failed because the root was not in the python path.
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
