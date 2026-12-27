[← Back to Projects](../projects/index.md)

# Beacon House AI Presentation Platform

A web app built for teachers to generate ready-to-edit Google Slides lessons from a topic prompt, class level, and subject, complete with slide outlines, content, images, charts, and speaker notes.

---

## What It Does

- Authenticates teachers with Google SSO (JWT tokens, domain restrictions, and email validation).
- Takes a topic (like "Boolean Algebra for Grade 9") along with class and subject options.
- Chains OpenAI GPT calls to classify slide types, draft slide content, generate speaker notes, and suggest improvements or extra slides.
- Creates a real Google Slides file via the Google Slides and Drive APIs, populated with the generated text and visuals.
- Emails the user a link and summary when the deck is ready.
- Tracks presentations created and usage stats for users and admins.

---

## How It Works

After signing in with Google SSO, a teacher submits a topic and class details from the Next.js dashboard. The FastAPI backend sends the prompt through chained OpenAI GPT calls with JSON schemas and prompt templates: first classifying the outline into slide types (intro, body, conclusion, and so on), then generating slide content, and finally writing slide-linked speaker notes. Validation and retry logic handle token limits, API failures, and schema mismatches before anything gets pushed to Google.

Once validated, the content service calls the Google Slides and Drive APIs asynchronously to build the presentation, add images and charts, and handle file permissions. Metadata, outlines, AI responses, images, and linked speaker notes are saved in MongoDB via Prisma ORM across `User`, `Presentation`, and `SpeakerNote` models.

---

## Architecture

```text
User (Teacher)
  ↓
Frontend
  -> Dashboard, topic form, class/subject selection
  ↓
Backend
  -> Auth Service
  -> AI Service
  -> Content Service
  -> Notes Service
  -> Suggestion Service
  -> Analytics Service
  ↓
Database
  ↓
Email Service (presentation links and summary)
  ↓
User receives Google Slides link
```

---

## Tech Stack

- **Frontend:** Next.js 14, React, NextUI v2, Tailwind CSS, TypeScript
- **Backend:** FastAPI (Python, async), Uvicorn, Poetry
- **Database:** MongoDB (via Prisma ORM)
- **AI/ML:** OpenAI GPT (API, prompt chaining, JSON schemas)
- **Integrations:** Google Slides API, Google Drive API, Google SSO (OAuth/JWT), email notifications
- **Infrastructure:** Vercel (frontend), environment-based config
