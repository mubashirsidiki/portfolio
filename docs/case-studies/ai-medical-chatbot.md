[← Back to Projects](../projects/index.md)

# AI Medical Chatbot Backend

A backend system for clinics, hospitals, and telemedicine providers that handles patient and clinician chat, extracts text from scanned medical documents, and generates structured summaries. There is no frontend in this repo; it is built to plug into web or mobile apps over REST.

---

## What It Does

- **Conversational Q&A:** Understands medical context and terminology to answer patient or clinician questions.
- **Document OCR:** Pulls text from uploaded images and scanned PDFs using Google Vision API and Tesseract.
- **Summaries & Clinical Insights:** Chains OCR into GPT summarization to highlight key findings, diagnoses, and recommendations from unstructured notes or transcripts.
- **Workflow Automation:** Runs multi-step processes like patient intake and report generation with stored workflow state.

---

## How It Works

Each capability (chatbot, OCR, summarization, workflow) lives in its own service class behind a stateless REST API:

1. A client starts a chat session or uploads a document.
2. Uploaded files go to the OCR service (Google Vision or Tesseract), and extracted text is linked to the session via Prisma.
3. For chat or summary requests, the workflow engine chains AI calls (for example: OCR, then summarization, then Q&A) using OpenAI GPT-3.5/4.
4. Large documents are chunked to stay within token limits, while prompt sizing, caching, and fallback models keep latency and API costs down.
5. Output is post-processed, validated, formatted, and returned to the caller.

Real-time queries run synchronously; larger document sets can run in batch mode. Custom error classes and strict request validation keep sensitive data handling predictable.

---

## Architecture

```text
User (Patient / Clinician)
  ↓
Frontend UI (Web / Mobile)
  ↓
Backend API
  → Authentication & Validation
  → Workflow Engine ↔ Database (Patients, Reports, Sessions, Logs)
  ↓
[AI Processing]
  → Chatbot Service → LLM (Summary / Answer / Insight)
  → OCR Service → Text Extraction (Scanned Reports / Prescriptions)
  ↓
[Post-Processing & Formatting]
  ↓
API Response → Frontend UI → User
```

---

## Tech Stack

- **Backend:** Python (FastAPI/Flask-style REST architecture)
- **Database:** Prisma ORM (PostgreSQL, MySQL, etc.)
- **AI/ML & OCR:** OpenAI GPT-3.5/4, Google Vision API, Tesseract, prompt chaining
- **Tooling:** Poetry, ready for Docker/cloud deployment
