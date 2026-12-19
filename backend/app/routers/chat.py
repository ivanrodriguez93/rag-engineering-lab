from fastapi import APIRouter
from app.clients.ollama_client import generate_response
from app.schemas.chat_schema import ChatMessage, ChatRequest

router = APIRouter()

@router.post("/chat", tags = ["chat"])
async def chat(request: ChatRequest) -> ChatMessage:
    response = await generate_response(request.message)
    return response