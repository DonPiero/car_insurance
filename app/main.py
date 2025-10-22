from fastapi import FastAPI
from app.api.errors import add_exception_handlers
from app.api.routers import health, cars, policies, claims, history
from app.core.config import settings
from app.core.logger import setup_logging
from app.core.scheduling import start_scheduler



def create_app() -> FastAPI:
    logger = setup_logging(settings.log_level if hasattr(settings, "log_level") else "INFO")
    logger.info("Starting application ", app=settings.app_name)

    fast_app = FastAPI(title=settings.app_name)

    fast_app.include_router(health.router)
    fast_app.include_router(cars.router)
    fast_app.include_router(policies.router)
    fast_app.include_router(claims.router)
    fast_app.include_router(history.router)

    add_exception_handlers(fast_app)

    @fast_app.on_event("startup")
    async def on_startup():
        start_scheduler()
        logger.info("Scheduler started")

    @fast_app.on_event("shutdown")
    async def on_shutdown():
        logger.info("Application shutting down")

    return fast_app

app = create_app()
