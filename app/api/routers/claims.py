from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.responses import JSONResponse
from app.api.schemas import ClaimIn, ClaimOut
from app.api.deps import get_session
from app.core.logger import logger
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
            session=session,
            car_id=car_id,
            claim_date=payload.claimDate,
            description=payload.description,
            amount=payload.amount
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    '''
    claim_out = ClaimOut.model_validate(new_claim)
    response = JSONResponse(
        status_code=status.HTTP_201_CREATED,
        content=claim_out.model_dump(by_alias=True),
    )
    response.headers["Location"] = f"/api/cars/{car_id}/claims/{claim_out.id}"
    
    '''
    return new_claim
