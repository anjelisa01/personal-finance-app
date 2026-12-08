from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path


class Settings(BaseSettings):
    # Application settings
    APP_NAME: str = "Personal Finance Application"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    DATABASE_URL: str
    SECRET_KEY: str

    model_config = SettingsConfigDict(
        # env_file=".env",
        # env_file_encoding="utf-8"

        env_file=Path(__file__).resolve().parent / ".env",
        env_file_encoding="utf-8"
    )

settings = Settings()