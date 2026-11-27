from fastapi import FastAPI
from app.core.config import settings
from app.api.v1.endpoints.health import router as health_router

app = FastAPI(title=settings.project_name, version="0.1.1")

app.include_router(health_router)