from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.schemas import ClaimIn, ClaimOut
from app.db.session import get_session
from app.db import repositories as repo
from app.services import claim_service

router = APIRouter(prefix="/api/cars", tags=["claims"])


# ---------------------------------------------------------
# 🟢 POST /api/cars/{carId}/claims
# ---------------------------------------------------------
@router.post("/{car_id}/claims", response_model=ClaimOut, status_code=status.HTTP_201_CREATED)
async def create_claim_for_car(
    car_id: int,
    payload: ClaimIn,
    session: AsyncSession = Depends(get_session)
):
    """Register a new insurance claim for a specific car."""

    # Check if car exists
    if not await repo.car_exists(session, car_id):
        raise HTTPException(status_code=404, detail="Car not found")

    try:
        new_claim = await claim_service.create_claim(
            repository=repo,
            car_id=car_id,
            claim_date=payload.claimDate,
            description=payload.description,
            amount=payload.amount
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    # Save to DB
    saved_claim = await repo.add_claim(session, new_claim)

    # Include "Location" header
    return saved_claim