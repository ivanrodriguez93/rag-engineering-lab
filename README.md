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

The project uses the system Python installation due to
compatibility issues with Windows Smart App Control and
uv-managed Python distributions.

## Getting Started

### Backend

Install project dependencies:

```bash
cd backend
uv sync
```

Verify the Python environment:

```bash
uv run python --version
```

### Frontend

Coming soon.

## Architecture

The project follows a monorepo structure with independently
managed frontend and backend applications.

The backend is responsible for document processing, retrieval,
LLM integration and API endpoints.

The frontend provides the user interface for interacting
with the RAG system.

## Development Status

Work in progress.

## Commands

### Run backend

```bash
cd backend
uv run fastapi dev app/main.py
```

### Run backend test

```bash
cd backend
uv run python -m pytest -v
```