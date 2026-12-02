from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Project Manager API",
description="Backend для управления проектами, подпроектами и задачами.",
version="0.1.1")

@app.get("/health", tags=["System"])

async def heath_check():
    return {"status": "healthy"}