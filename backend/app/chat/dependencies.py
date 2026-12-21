from typing import Annotated
from fastapi import Depends
from app.chat.service import ChatService
from app.core.ollama.dependencies import OllamaClientDep

def get_chat_service(ollama_client: OllamaClientDep) -> ChatService:
    return ChatService(ollama_client)

# Reusable dependency alias for injecting the ChatService into FastAPI endpoints.
ChatServiceDep = Annotated[ChatService, Depends(get_chat_service)]