from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.models import Car
from app.api.schemas import CarOut
from app.db.session import get_session

router = APIRouter(prefix="/api/cars", tags=["cars"])

@router.get("/", response_model=list[CarOut])
async def list_cars(session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Car).order_by(Car.id))
    cars = result.scalars().all()

    if not cars:
        return []

    return cars
