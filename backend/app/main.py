from fastapi import FastAPI
from app.chat import chat_router
from app.health import health_router

app = FastAPI()
app.include_router(health_router.router)
app.include_router(chat_router.router)
