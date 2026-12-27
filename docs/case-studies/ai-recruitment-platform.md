[← Back to Projects](../projects/index.md)

# AI Recruitment & Interview Platform

A modular hiring platform built with FastAPI and Next.js that automates candidate screening over audio and text using OpenAI models, Whisper, and text-to-speech.

---

## What It Does

- Runs automated candidate interviews over audio or text.
- Transcribes candidate speech with Whisper and generates follow-up questions, transcripts, and summaries with GPT-4 and GPT-3.5.
- Converts text prompts back to spoken audio with TTS.
- Logs API and service usage per app in MongoDB for recruiter and admin reporting.
- Provides separate user and admin portals in Next.js.

---

## How It Works

A candidate starts an interview in the web portal and submits either audio or text. The backend routes audio requests to the speech-to-text service, where Whisper transcribes the speech and the raw audio is saved to S3. Text requests go to the insights service, which calls OpenAI GPT-4 or GPT-3.5 to generate questions, summaries, and candidate assessments. When the app needs spoken prompts, it uses text-to-speech.

All routes run async through FastAPI middleware for CORS and usage tracking. Each call writes usage metrics and timestamps to a `Usage` model in MongoDB via Prisma ORM.

---

## Architecture

```text
User
  ↓
Frontend
  ↓
[Start Interview / Submit Audio or Text]
  ↓
Backend (STT, TTS, Interview Insights)
  -> Middleware (CORS, Usage Tracking)
  -> Audio: Whisper STT -> Cloud Storage Storage
  -> Text: OpenAI GPT (questions, summaries, Q&A)
  -> TTS: Text-to-Speech Service
  ↓
Database (usage logging)
  ↓
Response to Frontend (results, analytics, next steps)
```

---

## Tech Stack

- **Frontend:** Next.js 14, NextUI, Tailwind CSS, TypeScript, Framer Motion
- **Backend:** FastAPI (Python), Uvicorn, Poetry, Prisma ORM
- **Database & Storage:** MongoDB (via Prisma, `Usage` model), AWS S3 (audio storage)
- **AI/ML:** OpenAI (GPT-4, GPT-3.5), Whisper (STT), TTS
- **Infrastructure:** Poetry, environment-based configuration
