[← Back to Projects](../projects/index.md)

# WorkApply

An AI-powered job discovery and application platform built at [WorkApply](https://www.workapply.ai/). It scrapes raw job listings, enriches them with structured fields using LLMs (and a custom self-hosted model to keep costs and rate limits down), and ranks jobs for each user based on their onboarding profile and resume.

<p style="text-align:center;">
  <img src="../../assets/images/projects/workapply-banner.svg" alt="WorkApply architecture banner" class="award-frame banner-frame">
</p>

---

## What It Does

- **Job Intelligence Pipeline:** Scrapes job listings from external sources, saves them to the database, and uses an LLM to extract structured fields that simple regex or rule-based parsing kept getting wrong.
- **Custom Model Training & Self-Hosting:** Trained a custom model using data generated from stronger existing models and hosted it on a remote server once third-party API bills and rate limits started hurting.
- **Recommendation & Reranking:** Matches jobs to each user from onboarding and resume signals using vector-based semantic retrieval first, then reranks filtered results with embeddings and similarity scoring so recommendations stay relevant beyond hard keyword filters.
- **Observability, Evals & Cost Tracking:** Tracks LLM tracing and evaluation in Opik, with custom endpoints, database storage, and a monitoring dashboard measuring per-call costs.

---

## How It Works

The ingestion pipeline scrapes raw postings, stores them, and runs LLM enrichment to turn messy descriptions into reliable structured fields. To handle high volume without ballooning API bills or hitting rate limits, we distilled data from stronger models into a custom model hosted on a remote server.

When a user checks their feed, the recommendation flow starts with vector-based semantic retrieval driven by their onboarding data and resume, then reranks the filtered pool with embeddings and similarity scoring. Opik handles tracing and evaluation across the pipeline, while custom endpoints log exact per-call costs to a monitoring dashboard.

---

## Architecture

```text
Job Sources
  ↓
Job Scraper & Ingestion Pipeline
  → Stores Raw Listings → Database
  → Enriches Structured Fields → Self-Hosted Custom Model / LLM
  ↓
Vector Store (Job & Resume Embeddings)
  ↓
User (Onboarding Profile & Resume)
  ↓
Recommendation Engine
  → Stage 1: Vector-Based Semantic Retrieval
  → Stage 2: Embedding Reranking & Similarity Scoring
  ↓
Ranked Job Feed → Frontend
  ↓
Observability & Cost Tracking
  → LLM Tracing & Evals (Opik)
  → Per-Call Cost Logs → Database → Monitoring Dashboard
```

---

## Tech Stack

- **AI & ML:** LLMs, custom model training & self-hosting, embeddings, semantic retrieval & reranking
- **Backend & Data:** Python, FastAPI, NestJS, relational database, vector search
- **Frontend:** Next.js (React, TypeScript)
- **Observability & Cost Tracking:** Opik (LLM tracing & evals), custom cost-tracking endpoints & dashboard
