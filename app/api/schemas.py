from datetime import date, datetime
from pydantic import BaseModel, Field, condecimal, model_validator, field_validator


class OwnerBase(BaseModel):
    name: str
    email: str | None = None


class OwnerOut(OwnerBase):
    id: int

    class Config:
        from_attributes = True


class CarBase(BaseModel):
    vin: str
    make: str | None = None
    model: str | None = None
    yearOfManufacture: int | None = Field(None, alias="year_of_manufacture")
    ownerId: int | None = Field(None, alias="owner_id")


class CarOut(CarBase):
    id: int
    owner: OwnerOut | None = None

    class Config:
        from_attributes = True
        populate_by_name = True


class PolicyIn(BaseModel):
    provider: str | None = None
    startDate: date = Field(..., alias="start_date")
    endDate: date = Field(..., alias="end_date")

    @model_validator(mode="after")
    def check_dates(self):
        if self.endDate < self.startDate:
            raise ValueError("The end date cannot be before the start date.")
        elif not (1900 < self.startDate.year < 2100 and 1900 < self.endDate.year < 2100):
            raise ValueError("Dates must be between years 1900 and 2100.")
        return self


class PolicyOut(PolicyIn):
    id: int
    car_id: int
    logged_expiry_at: datetime | None = None

    class Config:
        from_attributes = True
        populate_by_name = True


class ClaimIn(BaseModel):
    claimDate: date = Field(..., alias="claim_date")
    description: str
    amount: condecimal(gt=0, max_digits=12, decimal_places=2)


class ClaimOut(ClaimIn):
    id: int
    car_id: int
    created_at: datetime

    class Config:
        from_attributes = True
        populate_by_name = True


class HistoryEvent(BaseModel):
    type: str
    policyId: int | None = None
    claimId: int | None = None
    startDate: date | None = None
    endDate: date | None = None
    claimDate: date | None = None
    provider: str | None = None
    amount: float | None = None
    description: str | None = None

    class Config:
        from_attributes = True
        populate_by_name = True
