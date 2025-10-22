from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

if __name__ == "__main__":
    import asyncio
    from app.db.session import engine

    async def init_db():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    asyncio.run(init_db())