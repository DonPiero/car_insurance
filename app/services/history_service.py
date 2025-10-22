async def get_car_history(repository, session, car_id: int):
    policies = await repository.get_policies_for_car(session, car_id)
    claims = await repository.get_claims_for_car(session, car_id)

    events = []

    for p in policies:
        events.append({
            "type": "POLICY",
            "policyId": p.id,
            "startDate": p.start_date,
            "endDate": p.end_date,
            "provider": p.provider
        })

    for c in claims:
        events.append({
            "type": "CLAIM",
            "claimId": c.id,
            "claimDate": c.claim_date,
            "amount": c.amount,
            "description": c.description
        })

    events.sort(key=lambda e: e.get("claimDate") or e.get("startDate"))

    return events