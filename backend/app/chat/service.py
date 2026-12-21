from app.core.clients.ollama import OllamaClient
from app.chat.schemas import ChatRequest, ChatMessage
from app.core.schemas import LLMMessage

class ChatService:
    def __init__(self, ollama_client: OllamaClient):
        self.ollama_client = ollama_client

    @staticmethod
    def _to_llm_message(message: ChatMessage) -> LLMMessage:
        """Convert a chat message into an LLM message to keep the public API contract independent of the inference client."""
        return LLMMessage.model_validate(message.model_dump())

    @staticmethod
    def _to_chat_message(message: LLMMessage) -> ChatMessage:
        """Convert an LLM message into a chat message to keep the public API contract independent of the inference client."""
        return ChatMessage.model_validate(message.model_dump())

    async def chat(self, request: ChatRequest) -> ChatMessage:
        llm_message = self._to_llm_message(request.message)
        response = await self.ollama_client.get_llm_response(llm_message)
        chat_message = self._to_chat_message(response)
        return chat_message