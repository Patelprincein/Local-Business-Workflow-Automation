"""
Application configuration — loads from .env file.
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Central settings object for the application."""

    # OpenAI
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    # Google Sheets
    GOOGLE_SHEETS_CREDENTIALS_FILE: str = os.getenv(
        "GOOGLE_SHEETS_CREDENTIALS_FILE", "credentials.json"
    )
    GOOGLE_SHEET_ID: str = os.getenv("GOOGLE_SHEET_ID", "")

    # App
    APP_HOST: str = os.getenv("APP_HOST", "0.0.0.0")
    APP_PORT: int = int(os.getenv("APP_PORT", "8000"))
    APP_ENV: str = os.getenv("APP_ENV", "development")

    # Mock mode — use in-memory data instead of real APIs
    MOCK_SHEETS: bool = os.getenv("MOCK_SHEETS", "true").lower() == "true"
    MOCK_OPENAI: bool = os.getenv("MOCK_OPENAI", "true").lower() == "true"

    @property
    def is_development(self) -> bool:
        return self.APP_ENV == "development"


settings = Settings()
