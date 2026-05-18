"""
config.py
─────────
Application-wide settings loaded from the .env file.

Using pydantic-settings gives us:
  • Automatic type coercion  (str → int for token expiry, etc.)
  • Clear documentation of every required env variable
  • A single import (`from config import settings`) across the codebase
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # Tell pydantic-settings to read from the .env file in the same directory.
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


# Singleton — import this everywhere instead of instantiating Settings() again.
settings = Settings()
