[← Back to Projects](../projects/index.md)

# Custom AI Math Tutor for the Classroom

Built for a German math teacher and her students. Generic chatbots could solve the homework, but they used different methods than the teacher taught in class, which just confused students. This app solves problems step by step using the teacher's exact approach.

---

## What It Does

- **Method-Aligned Solutions:** Walks students through math problems step by step in the teacher's classroom style.
- **Streaming Chat & History:** Real-time responses via Vercel AI SDK, with past sessions saved in Vercel KV so students can review earlier problems.
- **Auth:** NextAuth.js login with Google OAuth or credentials.

---

## How It Works

We went through three iterations before landing on a reliable setup:

1. **Generic LLMs (GPT-3.5):** Good at getting an answer, bad at matching the teacher's steps.
2. **Fine-tuning:** Trained on examples provided by the teacher so the tone and method lined up better.
3. **Hybrid database + LLM (final version):** Stored manual solutions from the class math books indexed by question number. When a student asks about a problem (e.g., "How do I solve equation 3.2 from the book?"), the backend looks up the teacher's solution, drops it into the prompt, and asks the fine-tuned model to explain it conversationally and handle follow-up questions.

That hybrid approach fixed both hallucinations and method mismatches without needing to constantly retrain the model.

---

## Architecture

```text
User → Frontend
    → [Login Page] → Auth API
        → [Success] → Chat Interface
            → [User submits question]
                → Backend
                    → [Check authentication]
                    → [Retrieve solution from DB by question number]
                    → [Construct AI prompt with solution]
                    → AI Model
                        → [Generate step-by-step explanation]
                    → Backend streams response
                → Frontend displays AI response in chat
            → [User asks follow-up] → (loop to Backend)
    → [Chat history/session stored in Session Store]
    → [Logout or continue]
```

---

## Tech Stack

- **Frontend:** Next.js 14 (App Router, React Server Components), React 18+, Tailwind CSS, shadcn/ui, Radix UI
- **Backend & Storage:** Next.js API routes, Server Actions, Vercel AI SDK, Vercel KV
- **Auth:** NextAuth.js (credentials + Google OAuth)
- **AI/ML:** OpenAI GPT-3.5/4 (with support for Anthropic, Cohere, Hugging Face, LangChain), custom fine-tuning, prompt engineering, manual textbook solution database
- **Infrastructure:** Vercel, TypeScript
