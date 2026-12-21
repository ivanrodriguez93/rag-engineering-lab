from app.core.clients.ollama import OllamaClient
from app.chat.schema import ChatMessage, ChatRequest

class ChatService:
    def __init__(self, ollama_client: OllamaClient):
        self.ollama_client = ollama_client

    async def chat(self, request: ChatRequest) -> ChatMessage:
        response = await self.ollama_client.get_llm_response(request.message)
        return response