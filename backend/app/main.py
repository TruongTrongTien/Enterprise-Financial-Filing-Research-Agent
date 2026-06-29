from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.chat import router as chat_router
from app.api.comparisons import router as comparisons_router
from app.api.health import router as health_router
from app.api.questions import router as questions_router
from app.core.config import settings

app = FastAPI(title="Enterprise Financial Filing Research Agent API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_allowed_origins_list,
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type"],
)
app.include_router(health_router)
app.include_router(questions_router)
app.include_router(comparisons_router)
app.include_router(chat_router)
