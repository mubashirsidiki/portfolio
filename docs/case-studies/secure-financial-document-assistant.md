[← Back to Projects](../projects/index.md)

# Pennywise: Financial Document Assistant for State Bank

An on-premises RAG assistant built for State Bank so staff can query sensitive financial PDFs and embedded images without sending core document data to external clouds.

---

## What It Does

- Accepts financial PDFs (including scanned tables and charts inside them) and extracts both text and image descriptions.
- Indexes document chunks in ChromaDB for semantic search.
- Answers natural language questions using a local 4-bit quantized Llama3 (8B) model grounded in the retrieved passages.
- Ships as an API-first FastAPI service with SSL support so it can plug into internal web or desktop tools.

---

## How It Works

When a file is uploaded, PyPDF2 extracts the text while an image-to-text step generates text descriptions for charts and embedded images (using GPT or similar models in hybrid setups). Both text and image descriptions get chunked, embedded with `all-MiniLM-L6-v2`, and saved to ChromaDB.

When a question is submitted, Langchain pulls the top matching chunks from ChromaDB and feeds them alongside the question into Llama3 (8B, 4-bit quantized) running on local hardware. Quantization keeps memory and latency manageable on internal servers.

1. Upload a PDF (with or without embedded images) to the ingestion backend.
2. Backend extracts text and image descriptions, chunks them, embeds them with `all-MiniLM-L6-v2`, and stores them in ChromaDB.
3. Send a question (for example, "What is the total revenue in Q2?") to the query service.
4. Semantic search retrieves the relevant chunks.
5. The local Llama3 model generates an answer using those chunks.

---

## Architecture

```text
User
  ↓
Uploads Document (PDF / Image) → [Ingestion Service]
  ↓
Backend
  → Extracts text from PDF
  → Detects images, generates text explanations
  → Splits content into chunks
  → Embeds chunks (text + image explanations)
  → Stores embeddings in Vector Store
  ↓
User
  ↓
Asks Question → [Query Service]
  ↓
Backend
  → Retrieves relevant chunks from Vector Store
  → Combines context with user question
  → Passes to LLM
  → Generates answer
  ↓
Returns Answer to User
```

---

## Tech Stack

- **Backend:** Python, FastAPI, Uvicorn (SSL), CORS and logging middleware
- **AI & RAG:** Llama3 (8B, 4-bit quantized), Langchain, Sentence Transformers (`all-MiniLM-L6-v2`), OpenAI API (optional hybrid/fallback)
- **Parsing:** PyPDF2, image-to-text modules
- **Vector Store:** ChromaDB
- **Deployment:** On-premises / local server (API-first; no specific frontend coupled to the repo)
