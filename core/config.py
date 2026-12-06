import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Load application settings from environment variables."""

    API_KEY = os.getenv("LLM_API_KEY")
    MODEL_NAME = os.getenv("LLM_MODEL", "gemini-3.5-flash-lite")
    SYSTEM_INSTRUCTION = os.getenv(
        "SYSTEM_INSTRUCTION",
        "You are Nova, a helpful, clear, and concise AI assistant.",
    )

    HOST = os.getenv("APP_HOST", "127.0.0.1")
    PORT = int(os.getenv("APP_PORT", 5000))
    DEBUG = os.getenv("APP_DEBUG", "False").lower() == "true"

