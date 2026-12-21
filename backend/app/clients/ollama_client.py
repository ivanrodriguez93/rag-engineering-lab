import httpx
from app.schemas.chat_schema import ChatMessage
import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL")
OLLAMA_TIMEOUT = os.getenv("OLLAMA_TIMEOUT")


async def generate_response(message: ChatMessage) -> ChatMessage:
    # async with -> Python se encarga de abrir el cliente y garantizar su cierre al salir del bloque, incluso si se produce una excepción.
    async with httpx.AsyncClient() as client:
        payload = {
            "model": OLLAMA_MODEL,
            "messages": [
                message.model_dump()
            ],
            "stream": False,
            "think": False
        }

        response = await client.post(
            f"{OLLAMA_BASE_URL}/api/chat",
            json=payload,
            timeout=float(os.getenv("OLLAMA_TIMEOUT", "60"))
        )

        # raise_for_status() -> retorna la respuesta, o una excepcion si el http code no es 2xx
        data = response.raise_for_status().json()

        return ChatMessage.model_validate(data["message"])