
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    APP_NAME: str = "WareSense AI"

    APP_VERSION: str = "1.0.0"

    APP_ENV: str = "development"

    DATABASE_URL: str = "sqlite:///./waresense.db"

    OPENAI_API_KEY: str = ""

    OPENAI_MODEL: str = "gpt-4.1-mini"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()
