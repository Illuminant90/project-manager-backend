from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Project Manager API",
description="Backend для управления проектами, подпроектами и задачами.",
version="0.1.1")

@app.get("/health",
        summary="Проверка работоспособности",
        description="Эндпоинт для проверки работоспособности",
        tags=["System"],
        responses={200: {"description": "Сервис работает нормально",
                        "content": {"application/json": {"example": {"status": "healthy",
                                                        "message": "pong"}}}}})

async def heath_check():
    return {"status": "healthy", "message": "pong"}