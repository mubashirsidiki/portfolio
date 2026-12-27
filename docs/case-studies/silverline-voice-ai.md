[← Back to Awards & Recognition](../about/awards.md)

# Silverline: Voice AI Assistant for the Elderly

<p style="text-align:center;">
  <img src="../../assets/images/projects/silverline-banner.jpg" alt="Silverline banner" class="award-frame" style="width:600px; max-width:100%; height:auto; margin:8px auto;">
</p>

---

## Why I Built It

In places like Pakistan, a lot of elderly people, and plenty of folks in remote areas, don't have smartphones, reliable internet, or the comfort to navigate apps in an emergency. When you need help, **dialing a phone number** should be enough.

No apps. No downloads. No typing. Just speak.

---

## What It Does

- **Direct Speech-to-Speech Voice AI**: Connects callers straight to OpenAI's Realtime API over custom WebSockets (no wrapper services like Vapi), keeping tone and emotional nuance intact with 7 soothing voice options.
- **Live Web Search via AgentPro**: Detects when a caller needs up-to-date info (nearby hospitals/pharmacies, weather, traffic, public services) and calls [AgentPro](https://github.com/traversaal-ai/AgentPro) to bypass model cutoffs.
- **Call Classification & Spam Prevention**: Automatically flags spam calls and categorizes conversations by type and intent (general inquiry, emergency, alarm-triggered).
- **Real-Time Analytics Dashboard**: Next.js dashboard tracking caller number, Twilio number, call type, duration, timestamp, spam status, and classification reason.
- **Live AI Backend Log Viewer**: Built a dedicated log viewer to surface raw WebSocket events, prompting, streaming, and recovery handling in real time, proving the voice stack was engineered from the ground up.

---

## Architecture

<p style="text-align:center;">
  <img src="../../assets/images/projects/silverline-architecture.png" alt="Silverline agentic architecture diagram" class="award-frame" style="width:600px; max-width:100%; height:auto; margin:8px auto;">
</p>

---

## Tech Stack

- **Voice & AI:** OpenAI Realtime API (direct WebSocket), [AgentPro](https://github.com/traversaal-ai/AgentPro), Traversaal Ares API
- **Telephony:** Twilio (custom dialpad server)
- **Backend & Data:** FastAPI (async), Prisma, MongoDB
- **Frontend & Observability:** Next.js, Tailwind CSS, custom real-time log viewer
- **Infrastructure:** Docker Compose
