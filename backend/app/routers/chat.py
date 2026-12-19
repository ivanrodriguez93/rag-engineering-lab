import logging
from fastapi import APIRouter
from app.clients.ollama_client import generate_response
from app.schemas.chat_schema import ChatMessage, ChatRequest
from fastapi import HTTPException

router = APIRouter()

@router.post("/chat", tags = ["chat"])
async def chat(request: ChatRequest) -> ChatMessage:
    try:
        response = await generate_response(request.message)
        return response
    except Exception:
        logging.exception("Failed to generate response")

        raise HTTPException(
            status_code=500,
            detail="Something went wrong. Please try again later."
        )