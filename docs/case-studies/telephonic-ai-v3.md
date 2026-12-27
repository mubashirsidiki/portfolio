[← Back to Projects](../projects/index.md)

# VeraVoice (Telephonic AI V3)

A telephony platform for inbound and outbound AI voice calls, with a web dialer, admin dashboard, call transcripts, and centralized Grafana logging.

---

## What It Does

- Runs real-time inbound and outbound phone calls with AI over Twilio and OpenAI GPT-4o WebSockets.
- Includes a web-based dialer and Next.js admin dashboard for managing agents, calls, permissions, notifications, and analytics.
- Handles speech-to-text, text-to-speech, dynamic conversation scenarios, session timeouts, end-call logic, and rate-limit retries.
- Supports agent onboarding, call transcription, quality/compliance monitoring, and live log viewing.

---

## How It Works

Calls come in through either a phone line (via Twilio) or the web dialer. The NestJS backend authenticates the user, pulls agent and session configs from PostgreSQL, and hands off the call to a dedicated Python FastAPI service.

The FastAPI service bridges Twilio and OpenAI GPT-4o over an async WebSocket, streaming audio and text both ways while adjusting prompts dynamically per business scenario. Call records and analytics flow back to PostgreSQL via MikroORM. Logs from every service ship through Promtail and Loki to Grafana.

1. Caller or agent starts a call via phone or the web dialer.
2. NestJS authenticates the request and loads agent/session data.
3. FastAPI opens an async WebSocket session with OpenAI GPT-4o and sets up prompts and voice settings.
4. Audio and text stream in real time between the caller, Twilio, FastAPI, and GPT-4o.
5. Transcripts and call metadata are stored in PostgreSQL and shown in the admin dashboard.
6. Promtail, Loki, and Grafana aggregate logs and system health metrics.

---

## Architecture

```text
User (Web Dialer / Phone)
    ↓
Frontend
    ↓
Backend
    → Authenticates user
    → Fetches agent/session data
    ↓
Telephony Gateway
    ↓
AI Backend
    → Receives call event
    → Sets up session, prompts, and voice model
    → Establishes live stream with LLM
    ↔ Streams audio/text to LLM
    ↔ Receives AI responses (text/audio)
    ↓
Telephony / Frontend
    → Delivers AI response to user in real time
    ↓
Backend
    → Logs call data, updates analytics
    ↓
Database
    → Stores user, agent, call, and analytics data
    ↓
Log Pipeline
    ↓
Monitoring Dashboard
    → Visualizes logs, analytics, and system health
```

---

## Tech Stack

- **Frontend:** Next.js (React, TypeScript), Tailwind CSS, Shadcn-ui, Zustand, Zod, Auth.js
- **Backend:** NestJS (TypeScript), MikroORM, PostgreSQL, Swagger/OpenAPI
- **AI Service:** Python, FastAPI, Uvicorn, OpenAI GPT-4o (async WebSocket)
- **Telephony:** Twilio
- **Infrastructure & Observability:** Docker, Docker Compose, Grafana, Loki, Promtail
