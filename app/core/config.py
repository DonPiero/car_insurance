from pathlib import Path

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Car Insurance API"
    database_url: str = "postgresql+asyncpg://car:car@localhost:5432/car_insurance"
    log_level: str = "INFO"
    scheduler_enabled: bool = True

settings = Settings()