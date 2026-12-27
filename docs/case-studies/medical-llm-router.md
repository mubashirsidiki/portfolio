[← Back to Projects](../projects/index.md)

# AI-Powered Medical Query Router

Upload a PDF of your medical records, ask a health question, and the app routes it to the right specialist agent instead of sending everything through one generic prompt.

---

## What It Does

- Parses uploaded PDF medical records and indexes them for semantic search.
- Classifies each incoming question into one of four specialties: General, Neurology, Cardiology, or Orthopedics. Defaults to General if classification is uncertain.
- Pulls relevant passages from the uploaded record and passes them to a dedicated agent for that specialty.
- Returns a markdown answer with a process summary and a medical disclaimer, plus a download button.
- Caches vector indexes locally by document hash so the same PDF only gets embedded once.

---

## How It Works

When a user uploads a PDF, LlamaParse extracts structured text and LlamaIndex chunks and embeds it into a local vector store. A lightweight registry tracks which document hashes are already indexed, which avoids re-embedding on repeat questions.

On a query, the app classifies the specialty, pulls matching context from the vector store, and hands both to the matching specialty agent. Each medical specialty has its own agent class with tailored prompting. Streamlit's session state keeps track of progress, logs, and outputs across turns.

1. Upload a PDF medical record.
2. Ask a question (for example, "Should I be concerned about my headaches?").
3. The LLM classifies the question into General, Neurology, Cardiology, or Orthopedics.
4. Semantic search retrieves relevant excerpts from the document.
5. The matching specialist agent writes a markdown response with a disclaimer.
6. The user reads the answer, reviews the step summary, and can download the result.

---

## Architecture

<p style="text-align:center;">
  <img src="../../assets/images/projects/router-chart.png" alt="Medical Query Router architecture diagram" class="award-frame" style="width:600px; max-width:100%; height:auto; margin:8px auto;">
</p>

---

## Tech Stack

- **Frontend:** Streamlit
- **Backend:** Python 3.11, LlamaIndex, custom workflow and agent classes
- **AI & Parsing:** NVIDIA LLMs (e.g., Llama-3) primary, OpenAI GPT-4o fallback, NVIDIA embedding models, LlamaParse
- **Storage:** Local file system vector indexes keyed by document hash
- **Config & Hosting:** `.env` environment config; runs on Streamlit Cloud or any Python server
