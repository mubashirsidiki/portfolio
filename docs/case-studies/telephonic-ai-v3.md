[← Back to Projects](../projects/index.md)

# Vera Voice

A voice AI receptionist built for dental clinics that handles concurrent inbound phone calls, remembers returning patients, runs live tool calls mid-conversation, and hands edge cases off to human staff when needed.

<p style="text-align:center;">
  <img src="../../assets/images/projects/vera-voice-banner.svg" alt="Vera Voice architecture banner" class="award-frame banner-frame">
</p>

---

## What It Does

- **Concurrent Inbound Voice Intake:** Answers multiple patient phone calls at the same time with natural two-way speech.
- **Real-Time Tool Calling:** Fetches live clinic data mid-call, routes workflows dynamically, and ends calls automatically once a conversation wraps up.
- **Patient History & Memory:** Pulls context from previous calls so returning callers don't have to repeat themselves.
- **Structured Call Classification:** Logs every call into a structured table tracking patient name, department, category, spam status, duration, booking date, summary, and full transcript.
- **Human-in-the-Loop Escalation:** Flags cases that need personal attention on the admin dashboard so a clinic representative can call the patient back.
- **Observability & Per-Call Cost Tracking:** Traces LLM behavior and evaluations in Opik while tracking exact per-call costs through custom endpoints and a database-backed monitoring dashboard.

---

## How It Works

When a patient calls the clinic's phone number, Twilio bridges the call into a LiveKit room connected to the Python voice agent. Before the agent responds, it checks caller history so past visits and preferences are already in context.

During the conversation, the agent uses live tool calling to look up real-time clinic info, handle scheduling or routing, and trigger an automatic hang-up when the interaction finishes cleanly. Once the call ends, the backend classifies the conversation into structured fields, writes the full transcript and summary to the database, and logs call cost metrics and Opik traces. Any call flagged for escalation shows up on the Next.js dashboard for a representative to follow up.

---

## Architecture

```text
Caller (Phone)
  ↓
Telephony Gateway
  ↓
Real-Time Voice Room
  ↓
AI Voice Agent
  → Loads Caller History & Memory
  → Streams Audio / Text ↔ LLM
  → Runs Live Tool Calls (Data Lookup, Routing, End Call)
  ↓
Post-Call Pipeline
  → Classifies Call (Name, Department, Category, Spam, Duration, Booking Date)
  → Saves Summary, Transcript & Escalation Flag → Database
  → Logs LLM Traces (Observability) & Per-Call Cost → Monitoring Dashboard
  ↓
Admin Dashboard
  → Human Representative Reviews Flagged Calls & Follows Up
```

---

## Tech Stack

- **Voice & Telephony:** Twilio, LiveKit
- **Frontend:** Next.js (React, TypeScript), Tailwind CSS, shadcn/ui
- **Backend & Storage:** Python, FastAPI, NestJS, PostgreSQL
- **Observability & Cost Tracking:** Opik (LLM tracing & evals), custom cost-tracking endpoints & dashboard
