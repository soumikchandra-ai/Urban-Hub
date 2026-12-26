"""Application settings, read from environment variables or .env."""
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "Urban Hub"
    db_host: str = "localhost"
    db_port: int = 5432
    db_name: str = "urbanhub"
    db_user: str = "urbanhub"
    db_password: SecretStr  # no default: startup fails if it is missing


settings = Settings()