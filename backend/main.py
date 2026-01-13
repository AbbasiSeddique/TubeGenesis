from fastapi import FastAPI
from app.core.config import settings
from app.api import endpoints

app = FastAPI(title=settings.PROJECT_NAME, version=settings.PROJECT_VERSION)

app.include_router(endpoints.router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"message": "Welcome to the YouTube Automation API"}
