from contextlib import asynccontextmanager
from fastapi import FastAPI
import httpx
from app.chat import router as chat
from app.core.config import Settings
from app.core.clients.ollama import OllamaClient


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize shared application resources at startup and release them at shutdown."""
    
    async with httpx.AsyncClient() as async_http_client:
        # GLOBAL DEPENDENCIES injection here
        app.state.settings = Settings()
        app.state.async_http_client = async_http_client
        app.state.ollama_client = OllamaClient(app.state.settings.ollama, async_http_client)
        yield

app = FastAPI(lifespan=lifespan)
app.include_router(chat.router)
