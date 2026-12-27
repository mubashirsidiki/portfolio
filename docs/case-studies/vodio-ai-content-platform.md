[← Back to Projects](../projects/index.md)

# Vodio.ai

Upload an article, PDF, or audio file, then ask questions, get summaries, or turn long articles into podcasts. Built with a Next.js web portal and a React browser extension backed by Python, LlamaIndex, Whisper, and GPT-4.

---

## What It Does

- Accepts articles, PDFs, and audio files from either the web dashboard or the browser extension.
- Transcribes audio with Whisper and indexes documents with LlamaIndex for semantic search.
- Runs Q&A, summarization, and key-point extraction using GPT-4.
- Converts long articles into podcast audio.
- Stores uploaded files in cloud storage (e.g., AWS S3) and keeps user, content, and conversation data in PostgreSQL.

---

## How It Works

When a user uploads content, a background job writes the raw file to S3 and saves metadata in PostgreSQL via Prisma. Audio files run through Whisper for transcription; documents are chunked and embedded with LlamaIndex so large files stay fast to search.

When the user asks a question, the backend pulls the matching context via LlamaIndex, builds a prompt from custom templates, manages session history, and sends it to GPT-4. The formatted answer streams back to the chat UI in the web app or browser extension.

1. Log in through the web portal or browser extension.
2. Upload an article, PDF, or audio file.
3. File saves to cloud storage; metadata saves to PostgreSQL.
4. Whisper transcribes audio or LlamaIndex indexes documents.
5. Ask a question or request a summary.
6. Backend retrieves context, builds the prompt, calls GPT-4, and returns the reply in chat.

---

## Architecture

```text
User → Web Portal / Browser Extension
    ↓
Frontend
    ↓
REST API
    ↓
[Content Upload]
    → Cloud Storage
    → Database
    ↓
[AI Pipeline Triggered]
    → (If audio) Speech-to-Text → Transcription
    → (If document) Indexer → Embedding & Indexing
    ↓
User Query (e.g., "Summarize this PDF")
    ↓
API receives query
    ↓
Retriever → Pulls relevant context
    ↓
Prompt Engine → Builds prompt for LLM
    ↓
GPT-4 → Generates response
    ↓
API processes and formats response
    ↓
Frontend displays AI response in chat
```

---

## Tech Stack

- **Frontend:** Next.js (web portal), React + Vite (browser extension), Tailwind CSS
- **Backend:** Python (FastAPI / Flask), REST APIs
- **Database & Storage:** PostgreSQL (via Prisma ORM), AWS S3 (or similar cloud bucket)
- **AI & ML:** OpenAI GPT-4, Whisper (API or local), LlamaIndex, custom prompt templates
- **Infrastructure:** Docker, CI/CD pipelines
