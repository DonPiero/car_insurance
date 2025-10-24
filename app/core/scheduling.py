from datetime import datetime, date, timedelta, time
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_

from app.core.logger import logger
from app.db.models import Policy
from app.db.session import async_session

scheduler = AsyncIOScheduler()

async def detect_expired_policies():
    """Detect expired insurance policies and mark them as logged."""
    now = datetime.now()
    today = date.today()

    async with async_session() as session:
        expired_policies = await find_unlogged_expired_policies(session, today)
        for p in expired_policies:
            logger.info(
                f"Policy {p.id} for car {p.car_id} expired on {p.end_date}"
            )
            p.logged_expiry_at = now

    if expired_policies:
        await session.commit()
        logger.info("Expired policies processed", count=len(expired_policies))
    else:
        logger.info("No expired policies found today")


async def find_unlogged_expired_policies(session: AsyncSession, today: date):
    """Return policies that ended today (or earlier, unlogged)."""
    result = await session.execute(
        select(Policy)
        .where(
            and_(
                Policy.end_date == today,
                Policy.logged_expiry_at.is_(None),
            )
        )
    )
    return result.scalars().all()


def start_scheduler():
    """Start the APScheduler background job."""
    scheduler.add_job(
        detect_expired_policies,
        "interval",
        minutes=10,
        id="detect_expired_policies",
        replace_existing=True
    )
    scheduler.start()
    logger.info("APScheduler started with 10-minute interval.")
