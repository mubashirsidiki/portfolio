[← Back to Projects](../projects/index.md)

# AI Study Guide Generator

A Python and Streamlit app that takes an academic PDF and a topic, parses the document into searchable chunks, and generates a structured Markdown study guide grounded in that file.

---

## What It Does

- Accepts academic PDF uploads and a target study topic (for example, "Quantum mechanics fundamentals").
- Parses PDFs with LlamaParse and builds a local vector store using NVIDIA embeddings and LlamaIndex.
- Uses retrieval-augmented generation (RAG) so answers come from the uploaded PDF instead of general model memory.
- Generates an outline, key questions, section answers, summaries, review questions, key terms, and study tips with OpenAI GPT-4o.
- Streams step-by-step progress and logs to the UI, and exports the guide as Markdown or plain text.
- Hashes each PDF and caches its vector embeddings locally so repeat queries on the same file don't re-index it.

---

## How It Works

The user uploads a PDF, enters a topic, and starts generation in the Streamlit UI. The file is saved to a temporary directory, hashed, and checked against a local vector store registry. If it's new, LlamaParse splits it into chunks, NVIDIA embedding models vectorize them, and LlamaIndex writes the index to disk.

From there, GPT-4o runs a multi-step flow: first it creates a study outline and key questions for the topic, then it queries the vector store to pull relevant document chunks for each question, and finally it drafts the full guide with an intro, summary, review questions, key terms, and study tips. Separate classes handle vector store management, document processing, and AI workflows inside the single Streamlit app.

---

## Architecture

<p style="text-align:center;">
  <img src="../../assets/images/projects/studyguidechart.jpg" alt="Study Guide Generator architecture diagram" class="award-frame" style="width:600px; max-width:100%; height:auto; margin:8px auto;">
</p>

---

## Tech Stack

- **Frontend:** [Streamlit](https://streamlit.io/)
- **Backend:** Python 3.11, [LlamaIndex](https://www.llamaindex.ai/)
- **AI/ML:** [OpenAI GPT-4o](https://platform.openai.com/docs/models/gpt-4o), NVIDIA LLMs and embedding models, LlamaParse
- **Storage:** Local file system (vector embeddings and hashed document registry)
- **Config:** `.env`, `python-dotenv`
