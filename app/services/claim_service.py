from datetime import date
from decimal import Decimal

from app.core.logger import logger
from app.db.models import Claim

async def create_claim(repository, session, car_id: int, claim_date: date, description: str, amount: Decimal):
    if not description or not description.strip():
        raise ValueError("Description must not be empty")

    if amount <= 0:
        raise ValueError("Amount must be greater than 0")

    new_claim = Claim(
        car_id=car_id,
        claim_date=claim_date,
        description=description.strip(),
        amount=amount,
    )

    saved = await repository.add_claim(session, new_claim)
    logger.info(
        "Claim created",
        claim_id=saved.id,
        car_id=car_id,
        claim_date=str(claim_date),
        description=description,
        amount=str(amount)
    )
    return saved