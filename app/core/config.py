from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Car Insurance API"
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/car_insurance"

    class Config:
        env_file = ".env"

settings = Settings()