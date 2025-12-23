# Implementation Plan: AI Todo Chatbot

**Branch**: `001-ai-todo-chat` | **Date**: 2025-12-20 | **Spec**: [specs/001-ai-todo-chat/spec.md](specs/001-ai-todo-chat/spec.md)
**Input**: Feature specification from `specs/001-ai-todo-chat/spec.md`

## Summary

This project implements a conversational AI Todo Chatbot. It features a React frontend using OpenAI ChatKit, a Python FastAPI backend, an MCP server for todo operations, and an OpenAI Agents SDK integration for natural language processing, all backed by a Neon Serverless PostgreSQL database.

## Technical Context

**Language/Version**: Python 3.12, Node.js 20+ (React)
**Primary Dependencies**: FastAPI, OpenAI Agents SDK, mcp (Python SDK), SQLModel, Better Auth, OpenAI ChatKit
**Storage**: Neon Serverless PostgreSQL
**Testing**: pytest (Backend/MCP), Jest/React Testing Library (Frontend)
**Target Platform**: Web (Cloud-hosted Backend & Frontend)
**Project Type**: Full-stack Web Application
**Performance Goals**: <2s chat response latency (p95)
**Constraints**: Stateless architecture, MCP-first design, Agent-driven workflow
**Scale/Scope**: Single-user MVP with multi-user architecture support

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] **I. Stateless Architecture**: State persisted to DB (Neon), no in-memory retention.
- [x] **II. MCP-First Design**: Todo operations exposed as MCP tools; Backend bridges to Agent.
- [x] **III. Conversational Interface**: Natural language is primary; UI is secondary.
- [x] **IV. Agent-Driven**: OpenAI Agents SDK orchestrates logic via MCP tools.
- [x] **V. Clean Separation**: Frontend -> Backend -> Agent/MCP -> DB.
- [x] **Tech Constraints**: Aligns with Constitution (ChatKit, FastAPI, Agents SDK, MCP, SQLModel, Neon).

## Project Structure

### Documentation (this feature)

```text
specs/001-ai-todo-chat/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
└── tasks.md             # Phase 2 output
```

### Source Code (repository root)

```text
backend/
├── app/
│   ├── api/             # FastAPI endpoints (auth, chat)
│   ├── core/            # Config, security, database
│   ├── mcp/             # MCP Server & Tool definitions
│   ├── models/          # SQLModel entities (User, Todo, Conversation)
│   └── services/        # Business logic & Agent integration
├── tests/
└── pyproject.toml

frontend/
├── src/
│   ├── components/      # Chat interface, Auth forms
│   ├── hooks/           # API integration hooks
│   └── pages/           # Route pages
└── package.json
```

**Structure Decision**: Monorepo with distinct `backend` (Python/FastAPI) and `frontend` (React/ChatKit) directories. MCP server logic resides within `backend` to share models/db access easily, though logically distinct.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| (None)    |            |                                     |