[← Back to Projects](../projects/index.md)

# Henry AI: Luxury Ranch Property Advisor

A real estate discovery app where buyers talk or type to "Henry," a SoulMachines digital human powered by OpenAI GPT-4o, to narrow down luxury ranch listings and inspect matches on an interactive map.

---

## What It Does

- Pairs a SoulMachines digital human interface with voice and text chat.
- Gives Henry a Western ranch-specialist persona that asks one clarifying question at a time (budget, location, property type, amenities) and steers off-topic chats back to property search.
- Queries a live SQLite property database through AI tool calls and presents matching listings with images, details, and an interactive Leaflet map.
- Updates recommendations dynamically as buyers refine their criteria.

---

## How It Works

When a user opens the Next.js app, the SoulMachines Web SDK loads Henry for voice and facial interaction alongside the chat UI and Leaflet map. Messages travel over REST and WebSocket endpoints to the FastAPI backend.

The backend passes the conversation to OpenAI GPT-4o with a custom system prompt and tool definitions. When the model has enough criteria, it calls the property fetch tool, which queries SQLite through Prisma ORM (`Property` model: price, type, location, amenities, images). GPT-4o turns the results into a conversational recommendation, and the frontend updates the chat, property cards, and map markers.

LangChain, HuggingFace, and PyTorch are included in the stack for future RAG extensions, and Ngrok handles public tunneling during local development.

---

## Architecture

```text
User
  ↓
Frontend
  -> Chat/voice UI and property map
  ↓
REST / WebSocket -> Backend
  -> LLM (system prompt + tool definitions)
  -> If property data needed: Database
  ↓
LLM generates recommendation or follow-up question
  ↓
Frontend updates chat, map, and property cards
```

---

## Tech Stack

- **Frontend:** Next.js (React), Tailwind CSS, Leaflet, SoulMachines Web SDK
- **Backend:** FastAPI (Python, async), Uvicorn, Poetry, Prisma ORM
- **Database:** SQLite (via Prisma ORM, `Property` model)
- **AI/ML:** OpenAI GPT-4o, SoulMachines, LangChain, HuggingFace, PyTorch
- **Infrastructure:** Vercel (frontend), Ngrok (local dev tunneling)
