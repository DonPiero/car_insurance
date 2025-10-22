from datetime import date
from app.db.models import Policy

async def create_policy(repository, car_id: int, provider: str, start_date: date, end_date: date):
    if end_date < start_date:
        raise ValueError("The end date cannot be earlier than the start date.")

    if await repository.has_active_policy_overlap(car_id, start_date, end_date):
        raise ValueError("The car already has an active policy in this time period.")

    new_policy = Policy(
        car_id=car_id,
        provider=provider,
        start_date=start_date,
        end_date=end_date,
    )

    return await repository.add_policy(new_policy)