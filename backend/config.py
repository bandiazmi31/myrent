import os
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg://myrent:myrent@localhost:5432/myrent",
    )
    app_title: str = "MyRent API"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
