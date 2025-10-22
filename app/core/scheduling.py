from datetime import datetime, date, timedelta
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.models import Policy
from app.db.session import async_session

from structlog import get_logger

logger = get_logger()
scheduler = AsyncIOScheduler()


async def detect_expired_policies():
    """Detect expired insurance policies and mark them as logged."""
    now = datetime.now()
    today = date.today()

    async with async_session() as session:
        expired_policies = await find_unlogged_expired_policies(session, today)
        for policy in expired_policies:
            logger.info(
                "Policy expired",
                policy_id=policy.id,
                car_id=policy.car_id,
                end_date=str(policy.end_date),
                late=policy.end_date < today,
            )
            policy.logged_expiry_at = now
        await session.commit()

    if expired_policies:
        logger.info("Expired policies processed", count=len(expired_policies))
    else:
        logger.info("No expired policies found")


async def find_unlogged_expired_policies(session: AsyncSession, today: date):
    """Return policies that ended today (or earlier, unlogged)."""
    result = await session.execute(
        select(Policy)
        .where(Policy.end_date <= today)
        .where(Policy.logged_expiry_at.is_(None))
    )
    return result.scalars().all()


def start_scheduler():
    """Start the APScheduler background job."""
    scheduler.add_job(
        detect_expired_policies,
        "interval",
        minutes=10,
        id="detect_expired_policies",
        replace_existing=True,
    )
    scheduler.start()
    logger.info("APScheduler started with 10-minute interval.")
