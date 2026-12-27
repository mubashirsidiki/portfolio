[← Back to Projects](../projects/index.md)

# AI-Powered Procurement Platform

A web app for managing procurement workflows with role-based views, forms, history tracking, and OpenAI-backed chat and Q&A.

---

## What It Does

- Lets users pick a role (buyer, seller, or agent) and loads the modules they need: procurement forms, chat, questions, and history.
- Stores procurement records and user actions in PostgreSQL using a Prisma `Collection` model.
- Connects FastAPI endpoints to the OpenAI API for chat, question answering, and procurement suggestions.

---

## How It Works

The Next.js frontend starts on a role selection screen and routes into modular React components for forms, chat, questions, and history. Actions hit a FastAPI backend organized with dedicated routers, CORS and logging middleware, and error handling.

Database reads and writes go through Prisma with connection retry logic. Endpoints that need NLP (chat or Q&A) call the OpenAI API using keys loaded via dotenv.

1. User picks a role on the landing page.
2. Frontend loads the matching form, chat, questions, or history module.
3. Requests go to the FastAPI backend.
4. The backend either writes/reads a collection record via Prisma or calls the OpenAI API.
5. Results return to update the UI.

---

## Architecture

```text
User
  ↓
Frontend
  ↓
[User Selection] → [Procurement Form] → [Chat] → [Questions] → [History]
  ↓
API Request (REST)
  ↓
Backend
  → [Collection Router: create | delete]
  → [AI Logic (if needed)]
  → [Database]
  ↓
Response
  ↓
Frontend UI Update
```

---

## Tech Stack

- **Frontend:** Next.js, React, Tailwind CSS
- **Backend:** FastAPI (Python), Uvicorn, Prisma ORM
- **Database:** PostgreSQL
- **AI:** OpenAI API, dotenv config
- **Infrastructure:** SSL support, CORS, logging middleware, environment-based config
