from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from app.db.models import Car, Claim, Policy


async def car_exists(session: AsyncSession, car_id: int) -> bool:
    result = await session.execute(
        select(Car.id).where(Car.id == car_id)
    )
    return result.scalar_one_or_none() is not None


async def get_car_by_id(session: AsyncSession, car_id: int):
    result = await session.execute(
        select(Car).where(Car.id == car_id)
    )
    return result.scalar_one_or_none()


async def get_policies_for_car(session: AsyncSession, car_id: int):
    result = await session.execute(
        select(Policy).where(Policy.car_id == car_id).order_by(Policy.start_date)
    )
    return result.scalars().all()


async def add_policy(session: AsyncSession, policy: Policy):
    session.add(policy)
    await session.commit()
    await session.refresh(policy)
    return policy


async def has_active_policy_overlap(
    session: AsyncSession, car_id: int, start_date, end_date
) -> bool:
    """Return True if there is a policy overlapping the given date range."""
    query = select(Policy).where(
        and_(
            Policy.car_id == car_id,
            Policy.end_date >= start_date,
            Policy.start_date <= end_date,
        )
    )
    result = await session.execute(query)
    return result.scalar_one_or_none() is not None


async def get_claims_for_car(session: AsyncSession, car_id: int):
    result = await session.execute(
        select(Claim).where(Claim.car_id == car_id).order_by(Claim.claim_date)
    )
    return result.scalars().all()


async def add_claim(session: AsyncSession, claim: Claim):
    session.add(claim)
    await session.commit()
    await session.refresh(claim)
    return claim
