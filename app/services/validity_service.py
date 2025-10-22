from datetime import date

async def is_car_insured(repository, session, car_id: int, check_date: date) -> bool:
    policies = await repository.get_policies_for_car(session, car_id)

    return any(p.start_date <= check_date <= p.end_date for p in policies)