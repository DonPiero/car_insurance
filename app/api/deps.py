from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import async_session


# Dependency: provide DB session per request
async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """Yield a database session for FastAPI routes."""
    async with async_session() as session:
        try:
            yield session
        finally:
            await session.close()