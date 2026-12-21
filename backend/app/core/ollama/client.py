import httpx
from app.core.schemas import LLMMessage
from app.core.ollama.config import OllamaSettings

class OllamaClient:
    def __init__(self, ollama_settings: OllamaSettings, async_http_client: httpx.AsyncClient):
        self.settings = ollama_settings
        self.async_http_client = async_http_client

    def get_full_url(self) -> str:
        return f"{str(self.settings.base_url).rstrip("/")}/api/chat"

    async def get_llm_response(self, message: LLMMessage) -> LLMMessage:
        payload = {
            "model": self.settings.model_name,
            "messages": [
                message.model_dump()
            ],
            "stream": False,
            "think": False
        }

        response = await self.async_http_client.post(
            self.get_full_url(),
            json=payload,
            timeout=self.settings.timeout
        )

        # raise_for_status -> Returns the response on success, or an HTTPStatusError for non-2xx HTTP status codes.
        data = response.raise_for_status().json()

        return LLMMessage.model_validate(data["message"])