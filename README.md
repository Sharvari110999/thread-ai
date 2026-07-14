## THREAD-AI

An AI meeting memory system that remembers past meetings, lets you ask questions across them, and detects when decisions or priorities change over time.

---

## ✨ Features

- Ingest meeting transcripts
- Extract structured meeting intelligence
  - Decisions
  - Blockers
  - Unresolved questions
  - People
  - Dependencies
- Generate semantic embeddings locally
- Store meeting memories in ChromaDB
- Semantic retrieval across historical meetings
- Answer organizational questions using a local LLM (Qwen via Ollama)
- Interactive Gradio interface

---

## Architecture

```
                Meeting Transcript
                        │
                        ▼
             Structured Information Extraction
                        │
                        ▼
             Meeting Summary Generation
                        │
                        ▼
               Sentence Embeddings
                        │
                        ▼
                   ChromaDB Memory
                        │
                        ▼
                 Semantic Retrieval
                        │
                        ▼
          Local LLM (Qwen 2.5 via Ollama)
                        │
                        ▼
              Grounded Organizational Answers
```

---

## Tech Stack

| Component | Technology |
|------------|------------|
| Language | Python |
| UI | Gradio |
| LLM | Ollama + Qwen2.5 |
| Embeddings | Sentence Transformers (all-MiniLM-L6-v2) |
| Vector Database | ChromaDB |
| Validation | Pydantic | Codex |

---

## Project Structure

```
thread-ai/

├── app.py
├── backend/
│   ├── embeddings.py
│   ├── extractor.py
│   ├── ingestion.py
│   ├── issue_detector.py
│   ├── llm.py
│   ├── memory.py
│   ├── rag.py
│   ├── schemas.py
│   ├── similarity.py
│   ├── vector_store.py
│   └── utils.py
│
├── data/
│
├── pyproject.toml
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/sharvari110999/thread-ai.git
cd thread-ai
```

Create a virtual environment

```bash
uv venv
```

Activate it

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

Install dependencies

```bash
uv sync
```

---

## Install Ollama

Download Ollama:

https://ollama.com/download

Pull the model:

```bash
ollama pull qwen2.5:3b
```

---

## Run the Application

```bash
python app.py
```

The Gradio interface will launch locally.

---

## Example Workflow

1. Paste a meeting transcript.
2. Click **Ingest Meeting**.
3. The system extracts structured meeting information.
4. Meeting memories are embedded and stored in ChromaDB.
5. Ask questions across all previously ingested meetings.

Example:

```
What did we decide about authentication?

What blockers are recurring?

Who owns the ChromaDB migration?
```

---

## Current Status

### ✅ Implemented

- Meeting ingestion
- Structured information extraction
- Local embeddings
- Semantic vector storage
- RAG pipeline
- Organizational Q&A

### 🚧 Planned

- Decision drift detection
- Recurring blocker analysis
- Meeting timeline visualization
- Retrieval evaluation dashboard
- Source citation improvements

---

## Motivation

Most AI meeting assistants stop at summarization.

Thread AI explores how meeting transcripts can become long-term organizational memory by combining structured extraction, semantic retrieval, and local large language models.

The project was built as an exploration of practical LLM systems using entirely open-source components.

---
