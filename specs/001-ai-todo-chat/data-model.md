# Data Model: AI Todo Chatbot

## ER Diagram

```mermaid
erDiagram
    User ||--o{ Todo : owns
    User ||--o{ Conversation : owns
    User {
        uuid id PK
        string email UK
        string password_hash
        datetime created_at
    }
    Todo {
        uuid id PK
        uuid user_id FK
        string title
        string description
        string status "pending|completed"
        datetime created_at
        datetime updated_at
    }
    Conversation {
        uuid id PK
        uuid user_id FK
        jsonb messages
        datetime created_at
        datetime updated_at
    }
```

## Entities

### User
- **id**: UUID, Primary Key
- **email**: String, Unique, Indexed
- **password_hash**: String
- **created_at**: DateTime, default UTC now

### Todo
- **id**: UUID, Primary Key
- **user_id**: UUID, Foreign Key -> User.id
- **title**: String, Required
- **description**: String, Optional
- **status**: Enum (pending, completed), default 'pending'
- **created_at**: DateTime, default UTC now
- **updated_at**: DateTime, onupdate UTC now

### Conversation
- **id**: UUID, Primary Key
- **user_id**: UUID, Foreign Key -> User.id
- **messages**: JSONB (List of message objects: role, content)
- **created_at**: DateTime, default UTC now
- **updated_at**: DateTime, onupdate UTC now
