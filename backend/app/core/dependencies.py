from fastapi import Request
from typing import Annotated
from fastapi import Depends
from app.core.clients.ollama import OllamaClient

def get_ollama_client(request: Request) -> OllamaClient:
    """Retrieve the shared Ollama client through the request's application state."""
    return request.app.state.ollama_client

# Reusable dependency alias for injecting the shared Ollama client into FastAPI endpoints.
OllamaClientDep = Annotated[OllamaClient, Depends(get_ollama_client)]
