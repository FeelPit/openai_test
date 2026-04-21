from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# .env рядом с пакетом app (не зависит от cwd при запуске uvicorn)
_APP_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=_APP_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    openai_api_key: str


settings = Settings()
