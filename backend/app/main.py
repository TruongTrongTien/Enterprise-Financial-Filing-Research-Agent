from fastapi import FastAPI

from app.api.health import router as health_router

app = FastAPI(title="Enterprise Financial Filing Research Agent API")
app.include_router(health_router)
