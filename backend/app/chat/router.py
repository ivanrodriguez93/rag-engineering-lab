import logging
from fastapi import APIRouter, HTTPException
from app.chat.schema import ChatMessage, ChatRequest
from app.core.dependencies import OllamaClientDep

router = APIRouter()

@router.post("/chat", tags = ["chat"])
async def chat(
    request: ChatRequest,
    ollama_client: OllamaClientDep, # Deps injection from dependencies.py
) -> ChatMessage:
    try:
        response = await ollama_client.get_llm_response(request.message)
        return response
    except Exception:
        logging.exception("Failed to generate response")

        raise HTTPException(
            status_code=500,
            detail="Something went wrong. Please try again later."
        )