[← Back to Projects](../projects/index.md)

# WorkApply

A multi-platform AI app spanning web, mobile, and a browser extension. It bundles AI chat, content and voice/text analysis, and a job scraper behind a single NestJS API and a separate Python FastAPI service for ML work.

---

## What It Does

- **AI Chat & Content Review:** Real-time chat, summarization, classification, language detection, and voice/text analysis.
- **Job Search & Analysis:** Custom Python scraper collects job listings and feeds them into the backend for enrichment and search.
- **Three Clients:** Works from a Next.js web app, an Expo mobile app, or a Vite browser extension.

---

## How It Works

All three clients talk to a NestJS REST API (running on Fastify). The API handles auth, validation, business logic, and Swagger/Redoc docs. Requests that need ML go over REST to a FastAPI service running HuggingFace Transformers, OpenAI models (e.g., GPT-4), or custom fine-tuned models. Large models stay cached locally using HuggingFace cache management to keep inference fast.

Job searches trigger the Python scraper microservice. PostgreSQL (via Prisma) stores users, chat history, job listings, and analysis results. Redis handles caching and BullMQ background queues.

---

## Architecture

```text
User (Web / Mobile / Extension)
    ↓
Frontend
    ↓
API Request (REST)
    ↓
Backend
    → Auth & Validation
    → Business Logic
    → Calls AI Service or Job Scraper
        ↓
    AI Service
        → Loads Model
        → Runs AI Task (NLP, Analysis, etc.)
        → Returns Result
    Job Scraper
        → Scrapes Job Data
        → Returns Data
    ↓
Backend
    → Stores/Retrieves Data
    → Caches Results
    ↓
Frontend
    → Displays Results to User
```

---

## Tech Stack

- **Frontend:** Next.js (React, TypeScript), Expo (React Native), Vite + React (browser extension)
- **Backend:** NestJS (Node.js, TypeScript), Fastify, Prisma ORM, Redis (BullMQ), Sentry, ESLint, Swagger/Redoc
- **Database:** PostgreSQL
- **AI & ML:** FastAPI (Python), Uvicorn, HuggingFace Transformers, OpenAI API (e.g., GPT-4), custom fine-tuned models
- **Infrastructure:** Docker, Docker Compose, Helm, Kubernetes, GCloud Registry, S3, Makefile, SSL and env config
