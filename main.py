from fastapi import FastAPI

from app.api.chat_router import router as chat_router
from app.api.health_router import router as health_router

app = FastAPI(title="test002")

app.include_router(health_router)
app.include_router(chat_router)
