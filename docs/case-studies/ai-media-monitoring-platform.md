[← Back to Projects](../projects/index.md)

# AI Media Monitoring Platform

Built for a media intelligence company that needed to track news across multiple sources without reading every article by hand. The system scrapes articles on a schedule, summarizes them, tags sentiment, and lets teams search, filter, and share results in a web dashboard.

---

## What It Does

- **Automated News Scraping:** Scheduled job modules pull articles from multiple sources.
- **Summarization:** Condenses long articles into short summaries using Hugging Face transformer models.
- **Sentiment Analysis:** Tags each article as positive, negative, or neutral.
- **Search, Filtering & Collaboration:** Teams can search by topic, filter by sentiment or date, and tag, comment on, or share articles.
- **Auth & Access Control:** Login and role-based access for teams.

---

## How It Works

When a user opens an article in the Next.js dashboard, the request hits FastAPI through authentication middleware. If the article already has a stored summary and sentiment score, it comes straight from the database. Otherwise, the news service sends the text to the LLM and sentiment modules, which run transformer models (e.g., GPT and BERT variants) from Hugging Face, save the results, and return them.

To keep large models manageable, weights are cached on disk and configured through environment variables. The backend scales horizontally with multiple workers, and custom middleware handles error responses and logging.

---

## Architecture

```text
User (Web Browser)
    ↓
Frontend
    ↓ (API Request: news query)
Backend
    ↓
[Authentication Middleware]
    ↓
[News Handler]
    ↓
[News Service]
    ↓
    ├─> [Database] ←→ (Check for existing article, summary, sentiment)
    │       ↓
    │   If not found:
    │       ↓
    │   [LLM Service] → [Hugging Face Model] (Summarization, Sentiment)
    │       ↓
    │   [Store results in Database]
    ↓
[API Response: Article + Summary + Sentiment]
    ↓
Frontend (Display Results)
    ↓
User (Reads, Filters, Shares)
```

---

## Tech Stack

- **Frontend:** Next.js, Tailwind CSS, TypeScript
- **Backend:** FastAPI (Python), Uvicorn, custom job modules for scheduled scraping
- **Database:** PostgreSQL (typical FastAPI setup for users, articles, summaries, and sentiment scores; indexed for search/filtering)
- **AI/ML:** Hugging Face Transformers, custom prompt engineering and sentiment modules, on-disk model caching
- **Infrastructure:** Docker (optional containerization), environment-based config, SSL
