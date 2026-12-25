
from pathlib import Path

from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict
)


BASE_DIR = Path(__file__).resolve().parent


class Settings(BaseSettings):

    APP_NAME: str = "TechPulse"

    APP_VERSION: str = "1.0.0"

    APP_ENV: str = "development"

    HOST: str = "127.0.0.1"

    PORT: int = 8000

    MONGODB_URL: str = (
        "mongodb://localhost:27017/"
    )

    DATABASE_NAME: str = "techpulse_db"

    NEWS_REFRESH_MINUTES: int = 15

    FRONTEND_URL: str = (
        "http://localhost:5173"
    )

    model_config = SettingsConfigDict(

        env_file=BASE_DIR / ".env",

        env_file_encoding="utf-8",

        extra="ignore"
    )


settings = Settings()
