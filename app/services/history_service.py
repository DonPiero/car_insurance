async def get_car_history(repository, car_id: int):
    policies = await repository.get_policies_for_car(car_id)
    claims = await repository.get_claims_for_car(car_id)

    events = []

    for p in policies:
        events.append({
            "type": "POLICY_START",
            "policyId": p.id,
            "date": p.start_date,
            "provider": p.provider
        })
        events.append({
            "type": "POLICY_EXPIRED",
            "policyId": p.id,
            "date": p.end_date,
            "provider": p.provider
        })

    for c in claims:
        events.append({
            "type": "CLAIM",
            "claimId": c.id,
            "date": c.claim_date,
            "amount": float(c.amount),
            "description": c.description
        })

    events.sort(key=lambda e: e["date"])

    return events