from pathlib import Path
from typing import Literal
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from functools import lru_cache


class Settings(BaseSettings):
    app_name: str = "Podcast RAG API"
    app_env: Literal["development", "testing",
                     "production"] = Field(default="development")
    debug: bool = True
    log_level: Literal["DEBUG", "INFO", "WARNING",
                       "ERROR", "CRITICAL"] = Field(default="INFO")
    qdrant_url: str = Field(default="http://localhost:6333")
    qdrant_collection: str = Field(default="podcast_chunks")
    embedding_model: str | None = None

    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parents[2] / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
        validate_default=True
    )

@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()