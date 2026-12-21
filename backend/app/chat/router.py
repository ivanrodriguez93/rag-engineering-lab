import logging
from fastapi import APIRouter, HTTPException
from app.chat.schemas import ChatMessage, ChatRequest
from app.chat.dependencies import ChatServiceDep

router = APIRouter()

@router.post("/chat", tags = ["chat"])
async def chat(
    request: ChatRequest,
    chat_service: ChatServiceDep, # Deps injection from dependencies.py
) -> ChatMessage:
    try:
        response = await chat_service.chat(request)
        return response
    except Exception:
        logging.exception("Failed to generate response")

        raise HTTPException(
            status_code=500,
            detail="Something went wrong. Please try again later."
        )