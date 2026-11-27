from fastapi import FastAPI

app = FastAPI(title="Project Manager", version="0.1")

@app.get('/')
async def root():
    return {"status": "ok", "message": "Project Manager API is running"}