from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from starlette import status


def add_exception_handlers(app):
    """Register global exception handlers."""

    # Handle 404s
    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException):
        # Default FastAPI already handles this, but we’ll structure it clearly
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": {
                    "code": exc.status_code,
                    "message": exc.detail or "An error occurred",
                    "path": str(request.url),
                }
            },
        )

    # Handle uncaught exceptions (like ValueError, etc.)
    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception):
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "error": {
                    "code": 500,
                    "message": "Internal server error",
                    "details": str(exc),
                    "path": str(request.url),
                }
            },
        )