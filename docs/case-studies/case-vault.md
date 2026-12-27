[← Back to Projects](../projects/index.md)

# CaseVault

A 100% private AI document intelligence workstation designed for law firms, legal teams, and enterprises. It lets teams search thousands of pages, summarize contracts, and compare case files with page-level citations while keeping every byte inside their own network.

<p style="text-align:center;">
  <img src="https://pub-592b63f1aa3141a791c3816d156128bb.r2.dev/case-studies/casevault-main-preview.png" alt="CaseVault preview" class="award-frame" style="width:600px; max-width:100%; height:auto; margin:8px auto;">
</p>

---

## What It Does

- **Private Document Research:** Ingests PDFs, contracts, and case files into encrypted local workspaces with zero third-party cloud leakage.
- **Cited Answers:** Searches across thousands of pages and returns answers linked to exact source page quotes.
- **Flexible Model Routing:** Switches cleanly between local model servers (for strict privacy) and cloud providers when allowed.
- **Modular Agent Skills & Audit Logs:** Supports document creation, chart generation, web search, SQL connectors, MCP servers, and full UTC activity audit trails.

---

## How It Works

1. Users import confidential PDFs, contracts, and reports into an isolated workspace.
2. Documents are chunked, embedded, and indexed in a configurable vector store.
3. Queries run against the chosen local or cloud model with retrieved context.
4. Responses include clickable page citations, and every upload, chat, prompt edit, and model switch is logged.

---

## Architecture

```text
User
  ↓
[Private Document Import]
  ↓
[Chunking & Vector Indexing]
  ↓
[Local or Cloud Model Router]
  ↔ [Agent Skills & Connectors]
  ↓
[Cited Answer + UTC Audit Log]
```

---

## Tech Stack

- **Frontend:** Vite, React SPA
- **Backend:** Node.js, Express API
- **Storage & Search:** Vector DB, PostgreSQL, SQLite
- **AI Routing:** LM Studio, Ollama, configurable cloud APIs, MCP servers
