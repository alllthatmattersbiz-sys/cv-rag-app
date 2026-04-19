# 📄 CV Chat RAG App

A simple AI-powered web app that lets users upload CVs (PDFs) and ask questions about them using Retrieval-Augmented Generation (RAG).

Built with LangChain, Anthropic Claude, and Streamlit.

---

## 🚀 Features

- Upload a CV (PDF)
- Ask questions like:
  - "What skills does this person have?"
  - "Summarize their experience"
  - "Are they suitable for a data role?"
- AI answers based only on the uploaded document

---

## 🧠 Tech Stack

- Streamlit (UI)
- LangChain (RAG orchestration)
- Anthropic Claude (LLM)
- ChromaDB (vector database)
- sentence-transformers (embeddings)
- PyPDF (document parsing)

---

## ⚙️ How it works

1. PDF is uploaded
2. Text is extracted and split into chunks
3. Embeddings are created for each chunk
4. Chunks are stored in a vector database
5. User asks a question
6. Relevant chunks are retrieved
7. Claude generates an answer using only that context

---

## ▶️ Run locally

```bash
pip install -r requirements.txt
python3 -m streamlit run app.py


export ANTHROPIC_API_KEY="your_key_here"
