from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "AI Open Source Contributor"
    environment: Literal["development", "staging", "production"] = "development"
    debug: bool = False
    api_v1_prefix: str = "/api/v1"

    llm_provider: str = "google_genai"
    llm_model: str
    llm_selection_mode: Literal["default", "manual", "auto"] = "default"
    llm_temperature: float = Field(default=0.2, ge=0, le=2)
    llm_max_retries: int = Field(default=3, ge=0)
    llm_timeout: int = Field(default=60, gt=0)

    # Google Gemini
    google_api_key: SecretStr


@lru_cache
def get_settings() -> Settings:
    return Settings()
