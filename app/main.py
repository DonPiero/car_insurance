from fastapi import FastAPI
from sqlalchemy.sql.util import clause_is_present

from app.api.routers import health, cars, policies, claims
from app.core.config import settings

def create_app() -> FastAPI:
    fast_app = FastAPI(title=settings.app_name)

    fast_app.include_router(health.router)
    fast_app.include_router(cars.router)
    fast_app.include_router(policies.router)
    fast_app.include_router(claims.router)

    return fast_app

app = create_app()
