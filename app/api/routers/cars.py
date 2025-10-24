from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from starlette.responses import JSONResponse

from app.db.models import Car
from app.api.schemas import CarOut
from app.api.deps import get_session

router = APIRouter(prefix="/api/cars", tags=["cars"])

@router.get("/", response_model=list[CarOut])
async def list_cars(session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Car).options(selectinload(Car.owner)))
    cars = result.scalars().all()

    return JSONResponse(
        content=[CarOut.model_validate(c).model_dump(by_alias=True, exclude_none=True) for c in cars],
        status_code=200,
    )
