"""Application configuration utilities."""

from __future__ import annotations

import logging
import os

from dotenv import load_dotenv

# Load environment variables from a local .env file if present.
load_dotenv()


class Settings:
    """Simple settings container backed by environment variables."""

    def __init__(self) -> None:
        self.app_name = os.getenv("APP_NAME", "AI Chatbot")
        self.app_env = os.getenv("APP_ENV", "development")
        self.log_level = os.getenv("LOG_LEVEL", "INFO")
        self.host = os.getenv("HOST", "127.0.0.1")
        self.port = int(os.getenv("PORT", "8000"))
        self.google_api_key = os.getenv("GOOGLE_API_KEY", "")
        self.model_name = os.getenv("MODEL_NAME", "gemini-3.5-flash")
        self.temperature = float(os.getenv("TEMPERATURE", "0.4"))

    def configure_logging(self) -> None:
        """Configure basic application logging."""
        logging.basicConfig(
            level=getattr(logging, self.log_level.upper(), logging.INFO),
            format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        )


settings = Settings()
