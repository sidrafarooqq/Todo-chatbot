# Manual Testing Guide: AI Todo Chatbot

## Setup
1. Start Backend: `cd backend && .venv\Scripts\uvicorn app.main:app --reload`
2. Start Frontend: `cd frontend && npm run dev`

## Test 1: Authentication
- [ ] Go to `/register`.
- [ ] Register with a new email/password.
- [ ] Verify redirect to `/chat`.
- [ ] Logout.
- [ ] Try to access `/chat` (should redirect to `/login`).
- [ ] Login with the registered account.

## Test 2: Task Creation
- [ ] Type "Add buy milk" in chat.
- [ ] Verify AI confirms creation.
- [ ] Verify in DB (or by asking "show tasks") that milk is there.

## Test 3: Task Retrieval
- [ ] Ask "What are my tasks?".
- [ ] Verify AI lists the tasks correctly.

## Test 4: Task Updates
- [ ] Ask "Mark milk as done".
- [ ] Verify AI confirms update.
- [ ] Ask "Show completed tasks" -> Verify milk is listed as completed.

## Test 5: Context
- [ ] Ask "Delete it" (referring to the milk task just discussed).
- [ ] Verify AI asks for clarification or deletes the correct task.

## Test 6: Deletion
- [ ] Ask "Delete the milk task".
- [ ] Verify task is removed.
