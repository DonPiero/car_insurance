from pathlib import Path

from pydantic_settings import BaseSettings

BASE_DIR = Path(__file__).resolve().parent.parent  # points to /app
DB_PATH = BASE_DIR / "db" / "car_insurance.db"     # -> /app/db/car_insurance.db

class Settings(BaseSettings):
    app_name: str = "Car Insurance API"
    database_url: str = f"sqlite+aiosqlite:///{DB_PATH}"
    log_level: str = "INFO"

    class Config:
        env_file = ".env"

settings = Settings()