import httpx
from app.schemas.chat_schema import ChatMessage

async def generate_response(message: ChatMessage) -> ChatMessage:
    # async with -> Python se encarga de abrir el cliente y garantizar su cierre al salir del bloque, incluso si se produce una excepción.
    async with httpx.AsyncClient() as client:
        payload = {
            "model": "qwen3:8b",
            "messages": [
                message.model_dump()
            ],
            "stream": False,
            "think": False
        }

        response = await client.post(
            "http://localhost:11434/api/chat",
            json=payload,
            timeout=60.0
        )

        # raise_for_status() -> retorna la respuesta, o una excepcion si el http code no es 2xx
        data = response.raise_for_status().json()

        return ChatMessage.model_validate(data["message"])