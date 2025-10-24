from datetime import date
from structlog import get_logger

from app.core.logger import logger


async def is_car_insured(repository, session, car_id: int, check_date: date) -> bool:
    policies = await repository.get_policies_for_car(session, car_id)

    valid = any(p.start_date <= check_date <= p.end_date for p in policies)
    logger.info(
        "Insurance validity checked",
        car_id=car_id,
        date=str(check_date),
        valid=valid,
        policies_found=len(policies)
    )
    return valid