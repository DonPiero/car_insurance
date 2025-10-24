from app.core.logger import logger
from app.core.config import settings
from fastapi import FastAPI
from app.api.errors import add_exception_handlers
from app.api.routers import health, cars, policies, claims, history
from app.core.scheduling import start_scheduler, scheduler

def create_app() -> FastAPI:

    fast_app = FastAPI(title=settings.app_name)

    fast_app.include_router(health.router)
    fast_app.include_router(cars.router)
    fast_app.include_router(policies.router)
    fast_app.include_router(claims.router)
    fast_app.include_router(history.router)

    add_exception_handlers(fast_app)

    if settings.scheduler_enabled:
        start_scheduler()
        logger.info("Scheduler started")
    else:
        logger.info("Scheduler disabled by configuration")

    return fast_app

app = create_app()
