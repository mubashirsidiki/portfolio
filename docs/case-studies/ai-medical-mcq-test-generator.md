[← Back to Projects](../projects/index.md)

# AI Medical MCQ Test Generator

A web app for medical students, teachers, and schools to generate practice multiple-choice questions from keywords or uploaded study documents, get instant answer explanations, and track scores over time.

---

## What It Does

- Generates MCQs from medical documents or keywords based on chosen difficulty and question count.
- Grades submitted answers with explanations and source references.
- Tracks test history and score breakdowns in a dashboard built with React Query, ApexCharts, and NextUI.
- Helps educators build question banks and practice tests faster.

---

## How It Works

The user uploads a medical document or enters keywords, picks a difficulty level and number of questions, and submits the request to the MCQ generation backend.

The FastAPI backend splits and embeds uploaded documents with LangChain and HuggingFace Transformers, storing the vectors in ChromaDB. On generation, it runs a semantic search to pull the most relevant chunks, builds a prompt, and calls OpenAI GPT to produce the questions, answer choices, and source references. Because medical distractors need to be plausible and accurate, the service runs validation checks and retries generation when an output misses the mark.

When the user submits answers, the frontend sends them to the feedback service. OpenAI GPT evaluates the responses and returns explanations alongside updated stats stored in MongoDB via Prisma.

---

## Architecture

```text
User
  ↓
Frontend
  ↓
[Generate MCQs] -> MCQ Generation Service
  ↓
Backend
  -> ChromaDB (retrieve relevant document chunks)
  -> OpenAI GPT (generate MCQs)
  -> Validate and format response
  ↓
Frontend displays MCQs
  ↓
User submits answers -> Feedback Service
  ↓
Backend
  -> OpenAI GPT (evaluate answers, write explanations)
  ↓
Frontend displays feedback, sources, and analytics
```

---

## Tech Stack

- **Frontend:** Next.js (React), Tailwind CSS, React Query, ApexCharts, NextUI
- **Backend:** FastAPI (Python), Uvicorn, Prisma ORM
- **Database:** MongoDB (users, usage stats, keywords), ChromaDB (document vectors)
- **AI/ML:** OpenAI GPT (API), HuggingFace Transformers, LangChain, PyTorch
- **Infrastructure:** Docker, Docker Compose
