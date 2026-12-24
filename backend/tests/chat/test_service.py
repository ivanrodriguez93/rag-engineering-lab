import httpx
import pytest
from unittest.mock import Mock
from app.chat.schemas import ChatRequest, ChatMessage
from app.core.schemas import LLMMessage
from app.core.ollama.client import OllamaClient
from app.chat.service import ChatService

@pytest.fixture()
def anyio_backend():
    """ Returning asyncio -> Use asyncio as the event loop for running asynchronous tests. """
    return "asyncio"


@pytest.fixture()
def get_llm_message_mock():
    return {
        "role": "user",
        "content": "Hello, I´m testing!"
    }

@pytest.fixture()
def get_llm_response_mock():
    return {
        "role": "assistant",
        "content": "Hello, you are testing."
    }


@pytest.mark.anyio()
async def test_chat_response(get_llm_message_mock, get_llm_response_mock):
    chat_message = ChatMessage(**get_llm_message_mock)
    chat_request = ChatRequest(message=chat_message)

    llm_user_message = LLMMessage(**get_llm_message_mock)
    llm_response = LLMMessage(**get_llm_response_mock)

    ollama_client_mock = Mock(spec=OllamaClient) # Aqui mock porque ya testeamos el http en test_client
    ollama_client_mock.get_llm_response.return_value = llm_response
    
    chat_service = ChatService(ollama_client=ollama_client_mock)
    response = await chat_service.chat(chat_request)

    ollama_client_mock.get_llm_response.assert_awaited_once_with(llm_user_message) # comprobar que es la misma respuesta
    assert response == ChatMessage(**get_llm_response_mock)


@pytest.mark.anyio()
async def test_chat_propagates_timeout(get_llm_message_mock, get_llm_response_mock):
    chat_message = ChatMessage(**get_llm_message_mock)
    chat_request = ChatRequest(message=chat_message)

    ollama_client_mock = Mock(spec=OllamaClient)
    ollama_client_mock.get_llm_response.side_effect = httpx.ReadTimeout("Request timed out") # Esta vez forzamos timeout

    chat_service = ChatService(ollama_client=ollama_client_mock)
    with pytest.raises(httpx.ReadTimeout) as timeout_error:
        await chat_service.chat(chat_request)