# NeuroDoc AI – Local RAG Document Chatbot

A privacy-focused AI document chatbot that allows users to upload PDF documents and ask questions based on their content.

Built using Python, FastAPI, Ollama, SQLite, HTML, CSS, and JavaScript. The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant document content before generating answers using a locally running Large Language Model.

## Features

- Upload and process PDF documents.
- Extract text from PDF pages.
- Clean and split text into smaller chunks.
- Generate embeddings using EmbeddingGemma.
- Store document chunks and embeddings in SQLite.
- Perform semantic similarity search using cosine similarity.
- Generate context-based answers using Qwen 2.5 3B.
- Display source document and page references.
- Reject questions when relevant document information is unavailable.
- Local document processing and AI inference.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| LLM | Qwen 2.5 3B |
| Embedding Model | EmbeddingGemma |
| LLM Runtime | Ollama |
| Database | SQLite |
| PDF Processing | PyPDF |
| Vector Search | Pure Python Cosine Similarity |

## Architecture

1. User uploads a PDF through the frontend.
2. FastAPI receives the PDF.
3. PDF text is extracted page by page.
4. Extracted text is cleaned and divided into chunks.
5. EmbeddingGemma generates vector embeddings.
6. Text chunks and embeddings are stored in SQLite.
7. When a user asks a question, the question is converted into an embedding.
8. Similarity search retrieves relevant document chunks.
9. Retrieved content is passed to Qwen 2.5 3B.
10. The model generates an answer based on the retrieved context.
11. The frontend displays the answer and source references.

## Project Structure

```text
local-rag-chatbot/
│
├── static/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── uploaded_documents/
│
├── database.py
├── pdf_extractor.py
├── text_processor.py
├── text_chunker.py
├── embedding_generator.py
├── document_store.py
├── process_document.py
├── similarity_search.py
├── llm_generator.py
├── rag_pipeline.py
├── main.py
│
├── rag_database.db
└── README.md
```

## Requirements

- Python 3.12
- Ollama
- Qwen 2.5 3B model
- EmbeddingGemma model
- VS Code

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd local-rag-chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

Install the Python packages used by the project:

```bash
python -m pip install fastapi uvicorn python-multipart pypdf requests
```

### 4. Download Ollama models

Make sure Ollama is installed and running.

```bash
ollama pull qwen2.5:3b
ollama pull embeddinggemma
```

### 5. Run the application

From the project root directory:

```bash
python -m uvicorn main:app --reload
```

### 6. Open the application

Visit:

```text
http://127.0.0.1:8000/
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Open the chatbot frontend |
| GET | `/health` | Check backend health |
| POST | `/upload` | Upload and process a PDF |
| POST | `/ask` | Ask a question about document content |

## Hallucination Reduction

The application includes several measures to reduce unsupported answers:

- Retrieve relevant document chunks before generating an answer.
- Use a similarity threshold to filter irrelevant results.
- Provide retrieved document content as the model context.
- Instruct the LLM to answer only from the supplied context.
- Abstain when relevant information is unavailable.
- Include source document and page references.

**Note:** Prompt restrictions and retrieval filtering reduce hallucinations but cannot guarantee that every generated answer is correct.

## Privacy

The application is designed for local processing. Documents, embeddings, and model inference are handled locally using SQLite and Ollama. Internet access is required initially to install dependencies and download models.

## Future Improvements

- Support multiple document formats.
- Add document management and deletion.
- Improve retrieval accuracy.
- Add conversation history.
- Add streaming responses.
- Improve document citation display.
- Add automated testing.

## Author

**Abinhav Suthan K S**

B.Tech – Artificial Intelligence and Data Science

---

*An educational project demonstrating Retrieval-Augmented Generation (RAG), local LLM integration, semantic search, and full-stack application development.*
