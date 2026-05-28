# Local RAG AI Assistant

A fully local Retrieval-Augmented Generation (RAG) chatbot built using:

- LangChain
- Ollama
- ChromaDB
- Streamlit
- Llama3
- Vector Embeddings

This project allows users to chat with their own documents using semantic search and local LLMs.

---

# Features

- Fully local AI assistant
- Semantic document search
- Vector database integration
- Retrieval-Augmented Generation (RAG)
- Streamlit chatbot UI
- ChromaDB vector storage
- Ollama local LLM support
- AI knowledge base querying

---

# Tech Stack

| Technology | Purpose |
|---|---|
| LangChain | RAG pipeline |
| Ollama | Local LLM inference |
| Llama3 | Answer generation |
| ChromaDB | Vector database |
| Streamlit | Frontend UI |
| Embeddings | Semantic search |

---

# Project Architecture

Document
↓
Chunking
↓
Embeddings
↓
Vector Database
↓
Retriever
↓
LLM
↓
Final Response

---

# Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/rag-assistant.git
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

### Windows

```bash
.\venv\Scripts\Activate.ps1
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Install Ollama

Download Ollama:

https://ollama.com/download

Pull models:

```bash
ollama pull llama3
ollama pull nomic-embed-text
```

---

# Run Ingestion Pipeline

```bash
python ingest.py
```

---

# Run Chatbot

```bash
streamlit run app.py
```

---

# Example Questions

- What is RAG?
- Explain embeddings
- What is MCP?
- Explain AI agents
- What is semantic search?

---

# Future Improvements

- PDF support
- Multi-document upload
- Chat memory
- AI agents
- MCP integrations
- Jira automation
- FastAPI backend
- Docker deployment

---

# Author

Built as a Generative AI learning project using local LLMs and RAG architecture.