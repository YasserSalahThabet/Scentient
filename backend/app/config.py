"""Application configuration using pydantic-settings.

Supports both SQLite (dev) and PostgreSQL (production).
All settings can be overridden via environment variables or .env file.
"""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # Application
    APP_NAME: str = "Scentient API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    API_PREFIX: str = "/api/v1"

    # Security
    SECRET_KEY: str = "change-me-in-production-scentient-2024"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24 hours
    REFRESH_TOKEN_EXPIRE_DAYS: int = 30

    # Database
    # SQLite (dev):  sqlite:///./scentient.db
    # PostgreSQL (prod): postgresql://user:pass@host:5432/db
    DATABASE_URL: str = "sqlite:///./scentient.db"

    # Stripe (optional, for premium subscriptions)
    STRIPE_SECRET_KEY: Optional[str] = None
    STRIPE_WEBHOOK_SECRET: Optional[str] = None

    # CORS — comma-separated list in env var, parsed here
    CORS_ORIGINS: str = "*"

    def get_cors_origins(self) -> list[str]:
        """Parse CORS_ORIGINS env var into a list."""
        if self.CORS_ORIGINS == "*" or not self.CORS_ORIGINS:
            return ["*"]
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "case_sensitive": True,
    }


settings = Settings()