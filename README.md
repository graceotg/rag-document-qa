# 📄 RAG Document Q&A System

A document question-answering system built with Python and OpenAI. Upload any `.txt` or `.pdf` file and ask questions about it. Built as Project 2 of my AI engineering journey.

---

## 🧠 What is RAG?

RAG stands for **Retrieval Augmented Generation**. Instead of sending an entire document to an LLM, RAG:

1. Splits the document into smaller chunks
2. Finds the chunks most relevant to your question
3. Sends only those chunks to the LLM to generate an answer

This makes answers more accurate and keeps costs low.

---

## ✨ Features

- Upload `.txt` or `.pdf` files
- Ask natural language questions about your document
- Uses OpenAI embeddings for semantic search (meaning-based, not just keyword matching)
- Simple browser UI via Gradio

---

## 🗂️ Project Structure

```
rag-document-qa/
│
├── app.py              # Gradio UI — run this to launch the app
├── file_reader.py      # Reads .txt and .pdf files
├── chunker.py          # Splits text into chunks
├── retriever.py        # Keyword-based retrieval (v1)
├── embedder.py         # Embeddings-based retrieval (v2)
├── qa.py               # Sends context + question to OpenAI
│
├── documents/          # Place your documents here
│
├── .env                # API key (not included in repo)
└── .gitignore
```

---

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/your-username/rag-document-qa.git
cd rag-document-qa
```

### 2. Install dependencies
```bash
pip install openai python-dotenv gradio pypdf numpy
```

### 3. Add your API key
Create a `.env` file in the root folder:
```
OPENAI_API_KEY=your_key_here
```

### 4. Run the app
```bash
python app.py
```

Then open the local URL shown in your terminal in a browser.

---

## 🔧 How It Works

### Stage 1 — Read the file
`file_reader.py` reads `.txt` files directly and extracts text from `.pdf` files page by page using `pypdf`.

### Stage 2 — Chunk the text
`chunker.py` splits the full text into 500-word chunks so the LLM isn't overwhelmed with too much content at once.

### Stage 3 — Find relevant chunks
`embedder.py` uses OpenAI's `text-embedding-3-small` model to convert both the question and each chunk into embeddings (lists of numbers representing meaning). It then uses **cosine similarity** to find the top 3 most relevant chunks.

### Stage 4 — Generate an answer
`qa.py` sends the question and retrieved chunks to `gpt-4o-mini` as context, which generates a grounded answer based only on the document.

---

## 🛠️ Tech Stack

- Python
- OpenAI API (`gpt-4o-mini`, `text-embedding-3-small`)
- Gradio
- pypdf
- NumPy
- python-dotenv

---

## 📌 Notes

- This project uses semantic search via embeddings — not just keyword matching
- The LLM is instructed to say if the answer isn't found in the document rather than hallucinate
- A keyword retrieval version (`retriever.py`) is also included for comparison
- Larger files take longer to process as each chunk requires a separate API call
- The larger the file, the less accurate results may be — 
  more chunks means more competition for the top 3 retrieved



