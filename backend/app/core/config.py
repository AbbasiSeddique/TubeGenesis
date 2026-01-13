import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "YouTube Automation Platform"
    PROJECT_VERSION: str = "0.1.0"
    
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    USE_MOCK: bool = os.getenv("USE_MOCK", "false").lower() == "true"
    
    # Gemini API Key
    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "")

    class Config:
        env_file = ".env"

settings = Settings()
