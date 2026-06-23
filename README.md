# OpenShift Copilot — Local RAG over OpenShift & Kubernetes Books

A local Retrieval-Augmented Generation (RAG) system that lets you ask natural-language
questions about OpenShift and Kubernetes and get answers grounded in your own collection
of book PDFs. It uses [ChromaDB](https://www.trychroma.com/) for vector storage,
[Sentence Transformers](https://www.sbert.net/) (`BAAI/bge-small-en-v1.5`) for embeddings,
[PyMuPDF](https://pymupdf.readthedocs.io/) for PDF parsing, and a local
[Ollama](https://ollama.com/) model (`llama3.2`) for generation.

> **Note:** Book PDFs are **not** included in this repository. Add your own PDFs to the
> `books/` folder before running the ingestion step.

## Features

- Parse and chunk PDF books page-by-page with configurable chunk size and overlap.
- Embed chunks locally and persist them in a Chroma vector store.
- Semantic search over your library (`query.py`).
- Grounded Q&A with a local LLM that answers **only** from the supplied book context (`rag.py`).

## Project structure

```
.
├── books/            # Your PDF library (PDFs git-ignored; add your own)
├── code/
│   ├── ingest_books.py   # Parse PDFs, chunk, embed, and store in Chroma
│   ├── query.py          # Semantic search over the vector store
│   ├── rag.py            # Ask a question, retrieve context, answer with Ollama
│   ├── count_pages.py    # Utility: count pages across the library
│   └── test_pdf.py       # Utility: quick PDF parsing test
├── vectorstore/      # Generated Chroma database (git-ignored)
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com/) installed and running locally, with the model pulled:
  ```bash
  ollama pull llama3.2
  ```

## Setup

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Add your book PDFs under `books/`, for example:
   ```
   books/
   ├── books-1/
   │   └── openshift-for-developers.pdf
   └── books-2/
       └── kubernetes-up-and-running.pdf
   ```

## Usage

All scripts are run from inside the `code/` directory (paths are relative).

1. **Ingest the books** (build the vector store):
   ```bash
   cd code
   python ingest_books.py
   ```

2. **Ask a grounded question** (RAG with Ollama):
   ```bash
   python rag.py
   # Question: How do I create a route in OpenShift?
   ```

3. **Or run a raw semantic search** (no LLM):
   ```bash
   python query.py
   ```

## Configuration

Key parameters can be tuned at the top of `code/ingest_books.py`:

| Setting           | Default | Description                              |
| ----------------- | ------- | ---------------------------------------- |
| `CHUNK_SIZE`      | 1000    | Characters per text chunk                |
| `OVERLAP`         | 200     | Character overlap between chunks         |
| `MIN_PAGE_CHARS`  | 100     | Skip pages with less than this much text |
| `EMBED_BATCH_SIZE`| 64      | Batch size used when embedding chunks    |

## License

This project is provided as-is. The book PDFs you add are subject to their own licenses
and are intentionally excluded from version control.
