from datetime import date
from decimal import Decimal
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

    return await repository.add_claim(session, new_claim)
