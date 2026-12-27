[← Back to Projects](../projects/index.md)

# AI Drone Pilot Assessment & Feedback Platform

A platform for drone training organizations and individual pilots to assess flight readiness through chat. Instead of filling out static forms, pilots talk to an AI assistant that extracts their experience level, gives feedback, and recommends training modules.

---

## What It Does

- **Conversational Assessment:** Pilots chat with an AI agent that evaluates readiness and answers drone-related questions.
- **Profile Extraction:** Pulls structured experience, goals, and knowledge out of free-form chat messages.
- **Module Recommendations:** Suggests training modules based on the pilot's background.
- **Real-Time Console:** React web interface with live chat, feedback, transcript review, interactive maps (Leaflet), and 3D views (Three.js).

---

## How It Works

The app splits web orchestration from AI logic:

1. A user starts a session in the React frontend and sends a message or assessment prompt.
2. NestJS validates and logs the request, then forwards it to the FastAPI AI service.
3. FastAPI fills a prompt template and calls OpenAI GPT (e.g., GPT-4) via the Python SDK, with retry decorators for failed calls.
4. Custom parsing pulls structured profile, assessment, and recommendation data out of the model's response (even when formatting drifts).
5. NestJS saves the results and chat history through Prisma and returns the structured response to the frontend.

A separate Node.js relay server handles real-time communication (including OpenAI Realtime API traffic from the browser) so API keys stay off the client. Global middleware covers CORS, validation, and error handling.

---

## Architecture

```text
User
  ↓
Frontend
  → User enters input (chat, assessment, feedback)
  ↓
Backend API
  → Receives request
  → Validates and logs input
  ↓
AI Backend
  → Receives request from main backend
  → Crafts prompt for LLM
  → Calls LLM
  → Parses and validates AI response
  ↓
Backend API
  → Stores results in database
  → Returns structured response to frontend
  ↓
Frontend
  → Displays feedback, recommendations, and chat history
  → User continues interaction or explores further
```

---

## Tech Stack

- **Frontend:** React (TypeScript), React Router, Leaflet, Three.js, OpenAI Realtime API (browser client), Sass
- **Backend:** NestJS (Node.js, TypeScript), Prisma ORM (PostgreSQL or MySQL), Axios, Swagger, class-validator
- **AI Backend:** FastAPI (Python), Uvicorn, OpenAI Python SDK (GPT-4), custom prompt templates and parsing
- **Tooling:** Poetry, npm, modular microservices layout (ready for Docker/Kubernetes)
