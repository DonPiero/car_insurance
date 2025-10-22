from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import date

from app.api.schemas import PolicyIn, PolicyOut
from app.db.session import get_session
from app.db import repositories as repo
from app.services import policy_service, validity_service

router = APIRouter(prefix="/api/cars", tags=["policies"])


# ---------------------------------------------------------
# 🟢 POST /api/cars/{carId}/policies
# ---------------------------------------------------------
@router.post("/{car_id}/policies", response_model=PolicyOut, status_code=status.HTTP_201_CREATED)
async def create_policy_for_car(
    car_id: int,
    payload: PolicyIn,
    session: AsyncSession = Depends(get_session)
):
    """Register a new insurance policy for a car."""

    # Check if car exists
    if not await repo.car_exists(session, car_id):
        raise HTTPException(status_code=404, detail="Car not found")

    try:
        new_policy = await policy_service.create_policy(
            repository=repo,
            car_id=car_id,
            provider=payload.provider,
            start_date=payload.startDate,
            end_date=payload.endDate
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    # Actually add to DB
    saved_policy = await repo.add_policy(session, new_policy)
    return saved_policy


# ---------------------------------------------------------
# 🔵 GET /api/cars/{carId}/insurance-valid?date=YYYY-MM-DD
# ---------------------------------------------------------
@router.get("/{car_id}/insurance-valid")
async def check_insurance_validity(
    car_id: int,
    date_str: str = Query(..., description="Date in format YYYY-MM-DD"),
    session: AsyncSession = Depends(get_session)
):
    """Check if a car has valid insurance on a specific date."""

    # Validate car
    if not await repo.car_exists(session, car_id):
        raise HTTPException(status_code=404, detail="Car not found")

    # Validate date format
    try:
        check_date = date.fromisoformat(date_str)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid date format. Use YYYY-MM-DD.")

    # Range validation (1900–2100)
    if check_date.year < 1900 or check_date.year > 2100:
        raise HTTPException(status_code=400, detail="Date out of valid range (1900–2100).")

    valid = await validity_service.is_car_insured(repo, car_id, check_date)

    return {"carId": car_id, "date": check_date.isoformat(), "valid": valid}
