from fastapi import FastAPI

from app.api.questions import router as questions_router
from app.api.health import router as health_router

app = FastAPI(title="Enterprise Financial Filing Research Agent API")
app.include_router(health_router)
app.include_router(questions_router)
