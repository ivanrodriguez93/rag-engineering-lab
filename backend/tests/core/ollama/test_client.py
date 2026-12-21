import httpx
import pytest
from app.core.ollama.client import OllamaClient, OllamaSettings
from app.core.schemas import LLMMessage


@pytest.fixture()
def anyio_backend():
    """ Returning asyncio -> Use asyncio as the event loop for running asynchronous tests. """
    return "asyncio"


@pytest.fixture()
def test_settings():
    return {
        "model_name": "my_model",
        "base_url": "http://localhost:11434",
        "timeout": 10
    }


@pytest.fixture()
def test_llm_message():
    return {
        "role": "user",
        "content": "Hello, I´m testing!"
    }


def handler(request):
    return httpx.Response(
        200, 
        json={
            "message": {
                "role": "assistant",
                "content": "This is a test response."
            }
        }
    )

@pytest.mark.anyio()
async def test_get_llm_response(test_settings, test_llm_message):
    """ @pytest.mark.anyio() -> Allow pytest to execute this async test and wait for its awaited operations. """
    ollama_settings = OllamaSettings(**test_settings)
    llm_message = LLMMessage(**test_llm_message)

    transport = httpx.MockTransport(handler)
    async with httpx.AsyncClient(transport=transport) as async_http_client:
        ollama_client = OllamaClient(ollama_settings, async_http_client)
        response = await ollama_client.get_llm_response(llm_message)

        assert response.role == "assistant"
        assert response.content == "This is a test response."
    
