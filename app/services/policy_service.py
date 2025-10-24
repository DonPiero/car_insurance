from datetime import date

from app.core.logger import logger
from app.db.models import Policy


async def create_policy(repository, session, car_id: int, provider: str, start_date: date, end_date: date):
    if end_date < start_date:
        raise ValueError("The end date cannot be earlier than the start date.")

    if await repository.has_active_policy_overlap(session, car_id, start_date, end_date):
        raise ValueError("The car already has an active policy in this time period.")

    new_policy = Policy(
        car_id=car_id,
        provider=provider,
        start_date=start_date,
        end_date=end_date,
    )

    saved = await repository.add_policy(session, new_policy)
    logger.info(
        "Policy created",
        policy_id=saved.id,
        car_id=car_id,
        provider=provider,
        start_date=str(start_date),
        end_date=str(end_date)
    )
    return saved