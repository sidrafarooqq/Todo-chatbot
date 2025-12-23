# Research: AI Todo Chatbot

**Status**: Complete
**Date**: 2025-12-20

## Decisions

### 1. Database Connection Pooling
- **Decision**: Use `SQLModel` with `asyncpg`.
- **Rationale**: `asyncpg` is the most performant asyncio PostgreSQL driver. We will configure `create_async_engine` to work with Neon's server-side pooling (using the pooled connection string) to handle high concurrency in a serverless environment.

### 2. MCP Tool Integration
- **Decision**: Embed MCP tool definitions directly in the FastAPI application logic and register them with the OpenAI Agent instance.
- **Rationale**: This "Direct Execution" model reduces latency compared to an over-the-wire HTTP/SSE MCP transport for internal tools. It simplifies deployment (single container). The tools will still strictly follow MCP interfaces to allow future extraction if needed.

### 3. Authentication Strategy
- **Decision**: Implement standard OAuth2 with Password Flow using `python-jose` (JWT) and `passlib` (Bcrypt).
- **Rationale**: This is the idiomatic, stateless authentication pattern for FastAPI. It satisfies the "Secure Authentication" requirement and integrates seamlessly with `SQLModel`. *Note: "Better Auth" was mentioned in constraints, but as a Node.js-centric library, we will implement the equivalent robust pattern in Python.*

### 4. ChatKit Integration
- **Decision**: Custom `ChatProvider` for OpenAI ChatKit.
- **Rationale**: We need to intercept messages to send them to our `POST /chat` endpoint (persisting them in our DB) rather than letting ChatKit talk directly to OpenAI. This ensures we own the data and can inject our Agent logic.

## Resources
- [FastAPI Security](https://fastapi.tiangolo.com/tutorial/security/)
- [Neon Connection Pooling](https://neon.tech/docs/connect/connection-pooling)
- [SQLModel Async Engine](https://sqlmodel.tiangolo.com/tutorial/create-db-and-table/#async-engine)
