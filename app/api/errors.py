from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from starlette import status

from app.core.logger import logger


def add_exception_handlers(app):
    """Register global exception handlers."""

    # Handle 404s
    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException):
        # Default FastAPI already handles this, but we’ll structure it clearly
        logger.warning(
            "HTTP exception",
            status_code=exc.status_code,
            detail=str(exc.detail),
            method=request.method,
            path=str(request.url),
        )

        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail or "An error occurred"},
        )

    # Handle uncaught exceptions (like ValueError, etc.)
    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception):
        logger.exception(
            "Unhandled exception",
            method=request.method,
            path=str(request.url),
        )

        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"detail": "Internal server error"},
        )
