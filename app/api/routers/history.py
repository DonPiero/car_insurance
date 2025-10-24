from fastapi import APIRouter, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.responses import JSONResponse

from app.api.deps import get_session
from app.core.logger import logger
from app.db import repositories as repo
from app.services import history_service
from app.api.schemas import HistoryEvent

router = APIRouter(prefix="/api/cars", tags=["history"])


# ---------------------------------------------------------
# 🟠 GET /api/cars/{carId}/history
# ---------------------------------------------------------
@router.get("/{car_id}/history", response_model=list[HistoryEvent])
async def get_car_history(
    car_id: int,
    session: AsyncSession = Depends(get_session)
):
    """Return a chronological list of all policy and claim events for a given car."""

    # Ensure car exists
    if not await repo.car_exists(session, car_id):
        raise HTTPException(status_code=404, detail="Car not found")

    # Build the full chronological history
    history = await history_service.get_car_history(repo, session, car_id)
    return JSONResponse(content=jsonable_encoder(history, exclude_none=True))
