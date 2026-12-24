# RAG

A full-stack Retrieval-Augmented Generation (RAG) application
designed to retrieve relevant information from documents and
generate contextualized responses using Large Language Models
(LLMs).

## Objectives

- Document ingestion and processing.
- Text chunking and embedding generation.
- Vector storage and semantic search.
- Context retrieval and prompt augmentation.
- LLM-powered response generation.
- Conversational web interface.
- Source citations and response evaluation.

## Project Structure

```text
rag/
├── backend/       # API and RAG pipeline
├── frontend/      # Web application
├── .gitignore
└── README.md
```

## Prerequisites

- Python 3.14.11 (official system installation)
- uv
- Git
- Ollama installed and running locally

The project uses the system Python installation due to
compatibility issues with Windows Smart App Control and
uv-managed Python distributions.

## Getting Started

### Backend

Start Ollama and download the model used by the example configuration.

```powershell
ollama pull qwen3:8b
```

From the repository root, install the backend dependencies, create the
local `.env` if needed, and start FastAPI.

```powershell
cd backend
uv sync
if (-not (Test-Path -LiteralPath '.env')) {
    Copy-Item -LiteralPath '.env.example' -Destination '.env'
}
uv run fastapi dev app/main.py
```

If you already have a `backend/.env`, check its Ollama settings against
`backend/.env.example`.

To verify the Python environment, run the following from `backend/`.

```powershell
uv run python --version
```

Open [Swagger UI](http://127.0.0.1:8000/docs) and send a `POST /chat`
request with this JSON body.

```json
{
  "message": {
    "role": "user",
    "content": "Explain RAG in one sentence."
  }
}
```

A successful request returns HTTP `200` with an assistant message containing
`role` and `content`.

Run the automated backend tests from `backend/`.

```powershell
uv run python -m pytest tests/ -v
```

The tests use simulated responses and can run with Ollama stopped.

### Frontend

Coming soon.

## Architecture

The project follows a monorepo structure with independently
managed frontend and backend applications.

The backend is organized by feature. `app/chat` defines the HTTP contract
and converts messages between the API and the LLM client. `app/core/ollama`
handles communication with the local inference server. FastAPI opens the
shared HTTP client during startup and closes it during shutdown.

The frontend provides the user interface for interacting
with the RAG system.
