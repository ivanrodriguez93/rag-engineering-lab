from unittest.mock import Mock
from fastapi import FastAPI
from fastapi.testclient import TestClient
import httpx
import pytest
from app.chat.service import ChatService
from app.chat.schemas import ChatMessage
from app.chat.router import router
from app.chat.dependencies import get_chat_service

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

def test_chat_returns_200(get_llm_message_mock, get_llm_response_mock):
    llm_response = ChatMessage(**get_llm_response_mock)

    app = FastAPI()
    app.include_router(router)

    chat_service_mock = Mock(spec=ChatService)
    chat_service_mock.chat.return_value = llm_response

    # Esto es por el ChatServiceDep, tenemos que sobreescribir esa dep
    def get_chat_service_mock_dependency():
        return chat_service_mock
    app.dependency_overrides[get_chat_service] = get_chat_service_mock_dependency
    
    test_client = TestClient(app)
    response = test_client.post(url="/chat", json={ "message": get_llm_message_mock })
    data = response.json()

    assert response.status_code == 200
    assert data == get_llm_response_mock


def test_chat_returns_422():
    app = FastAPI()
    app.include_router(router)

    chat_service_mock = Mock(spec=ChatService)

    # Esto es por el ChatServiceDep, tenemos que sobrescribir esa dep
    def get_chat_service_mock_dependency():
        return chat_service_mock
    app.dependency_overrides[get_chat_service] = get_chat_service_mock_dependency
    
    test_client = TestClient(app)
    response = test_client.post(url="/chat", json={}) # Json vacio para testear que salta error
    
    assert response.status_code == 422 # Unprocessable Content, contenido no valido del json
    data = response.json()["detail"]
    assert data[0]["type"] == "missing"
    assert data[0]["loc"] == ["body", "message"]
    chat_service_mock.chat.assert_not_awaited() # Comrpueba que la petición llegó a /chat y FastAPI la rechazó antes de invocar el servicio


def test_chat_returns_500(get_llm_message_mock):
    app = FastAPI()
    app.include_router(router)

    chat_service_mock = Mock(spec=ChatService)
    chat_service_mock.chat.side_effect = httpx.ReadTimeout("Request timed out") # Fuerza un timeout

    # Esto es por el ChatServiceDep, tenemos que sobrescribir esa dep
    def get_chat_service_mock_dependency():
        return chat_service_mock
    app.dependency_overrides[get_chat_service] = get_chat_service_mock_dependency
    
    test_client = TestClient(app)
    response = test_client.post(url="/chat", json={ "message": get_llm_message_mock })
    
    assert response.status_code == 500
    data = response.json()
    assert data == {'detail': 'Something went wrong. Please try again later.'}

    