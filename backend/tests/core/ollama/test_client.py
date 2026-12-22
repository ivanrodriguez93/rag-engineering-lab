import json
from typing import Never
import httpx
from pydantic import ValidationError
import pytest
from app.core.ollama.client import OllamaClient, OllamaSettings
from app.core.schemas import LLMMessage

@pytest.fixture()
def anyio_backend():
    """ Returning asyncio -> Use asyncio as the event loop for running asynchronous tests. """
    return "asyncio"


@pytest.fixture()
def get_settings_mock():
    return {
        "model_name": "my_model",
        "base_url": "http://localhost:11434",
        "timeout": 10
    }


@pytest.fixture()
def get_llm_message_mock():
    return {
        "role": "user",
        "content": "Hello, I´m testing!"
    }


def http_handler(request: httpx.Request) -> httpx.Response:
    return httpx.Response(
        200, 
        json={
            "message": {
                "role": "assistant",
                "content": "This is a test response."
            }
        }
    )

def http_invalid_response_handler(request: httpx.Request) -> httpx.Response:
    return httpx.Response(
        200, 
        json={
            "message": {
                "role": "invalid role",
                "content": "This is a test response."
            }
        }
    )

def http_error_handler(request: httpx.Request) -> httpx.Response:
    """Simulate an HTTP 500 response from the Ollama server."""
    return httpx.Response(
        500, 
        json={
            "message": "Something went wrong."
        }
    )

def http_timeout_handler(request: httpx.Request) -> Never:
    """Simulate a network timeout by raising ReadTimeout before receiving a complete HTTP response."""
    raise httpx.ReadTimeout("Request timed out", request=request)

@pytest.mark.anyio()
async def test_llm_response(get_settings_mock, get_llm_message_mock):
    """ @pytest.mark.anyio() -> Allow pytest to execute this async test and wait for its awaited operations. """
    ollama_settings = OllamaSettings(**get_settings_mock)
    llm_message = LLMMessage(**get_llm_message_mock)

    transport = httpx.MockTransport(http_handler)
    async with httpx.AsyncClient(transport=transport) as async_http_client:
        ollama_client = OllamaClient(ollama_settings, async_http_client)
        response = await ollama_client.get_llm_response(llm_message)

        assert response.role == "assistant"
        assert response.content == "This is a test response."

@pytest.mark.anyio()  
async def test_llm_request(get_settings_mock, get_llm_message_mock):
    ollama_settings = OllamaSettings(**get_settings_mock)
    llm_message = LLMMessage(**get_llm_message_mock)
    captured_requests: list[httpx.Request] = []

    def capture_request(request: httpx.Request) -> httpx.Response:
        captured_requests.append(request)
        return http_handler(request)

    transport = httpx.MockTransport(capture_request)
    async with httpx.AsyncClient(transport=transport) as async_http_client:
        ollama_client = OllamaClient(ollama_settings, async_http_client)
        await ollama_client.get_llm_response(llm_message)

        assert len(captured_requests) == 1

        request = captured_requests[0]
        assert request.method == "POST"
        assert request.url == "http://localhost:11434/api/chat"

        payload = json.loads(request.content)
        assert payload["model"] == get_settings_mock["model_name"]
        assert payload["messages"] == [get_llm_message_mock]
        assert payload["stream"] is False
        assert payload["think"] is False


@pytest.mark.anyio()  
async def test_llm_http_error(get_settings_mock, get_llm_message_mock):
    """Verify that the Ollama client raises an HTTPStatusError when the inference server returns HTTP 500."""
    ollama_settings = OllamaSettings(**get_settings_mock)
    llm_message = LLMMessage(**get_llm_message_mock)

    transport = httpx.MockTransport(http_error_handler)
    async with httpx.AsyncClient(transport=transport) as async_http_client:
        ollama_client = OllamaClient(ollama_settings, async_http_client)
        with pytest.raises(httpx.HTTPStatusError) as http_error:
            await ollama_client.get_llm_response(llm_message)

        assert http_error.value.response.status_code == 500

@pytest.mark.anyio()  
async def test_llm_timeout(get_settings_mock, get_llm_message_mock):
    ollama_settings = OllamaSettings(**get_settings_mock)
    llm_message = LLMMessage(**get_llm_message_mock)

    transport = httpx.MockTransport(http_timeout_handler)
    async with httpx.AsyncClient(transport=transport) as async_http_client:
        ollama_client = OllamaClient(ollama_settings, async_http_client)
        with pytest.raises(httpx.ReadTimeout) as timeout_error:
            await ollama_client.get_llm_response(llm_message)

@pytest.mark.anyio()
async def test_llm_invalid_response(get_settings_mock, get_llm_message_mock):
    ollama_settings = OllamaSettings(**get_settings_mock)
    llm_message = LLMMessage(**get_llm_message_mock)

    transport = httpx.MockTransport(http_invalid_response_handler)
    async with httpx.AsyncClient(transport=transport) as async_http_client:
        ollama_client = OllamaClient(ollama_settings, async_http_client)
        with pytest.raises(ValidationError) as validation_error:
            await ollama_client.get_llm_response(llm_message)

        error = validation_error.value.errors()[0]
        assert error["loc"] == ("role",)            # Verify that the validation error belongs to the role field
        assert error["type"] == "literal_error"     # and that it violates the literal_error constraint.
