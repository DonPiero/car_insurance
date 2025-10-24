from decimal import Decimal

from sqlalchemy import Integer, String, Date, ForeignKey, Numeric, Text, func, DateTime, Index
from sqlalchemy.orm import relationship, Mapped, mapped_column
from datetime import date, datetime
from app.db.base import Base


class Owner(Base):
    __tablename__ = "owner"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str | None] = mapped_column(String(255), nullable=True)

    cars: Mapped[list["Car"]] = relationship(
        back_populates="owner",
        cascade="all, delete-orphan"
    )


class Car(Base):
    __tablename__ = "car"
    __table_args__ = (
        Index("idx_car_vin", "vin", unique=True),  # car(vin) unique
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    vin: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    make: Mapped[str | None] = mapped_column(String(50), nullable=True)
    model: Mapped[str | None] = mapped_column(String(50), nullable=True)
    year_of_manufacture: Mapped[int | None] = mapped_column(Integer, nullable=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("owner.id", ondelete="CASCADE"), nullable=False)

    owner: Mapped["Owner"] = relationship(back_populates="cars")
    policies: Mapped[list["Policy"]] = relationship(
        back_populates="car",
        cascade="all, delete-orphan"
    )
    claims: Mapped[list["Claim"]] = relationship(
        back_populates="car",
        cascade="all, delete-orphan"
    )


class Policy(Base):
    __tablename__ = "policy"
    __table_args__ = (
        Index("idx_policy_car_dates", "car_id", "start_date", "end_date"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    car_id: Mapped[int] = mapped_column(ForeignKey("car.id", ondelete="CASCADE"), nullable=False)
    provider: Mapped[str | None] = mapped_column(String(100), nullable=True)
    start_date: Mapped[date] = mapped_column(Date, nullable=False)
    end_date: Mapped[date] = mapped_column(Date, nullable=False)
    logged_expiry_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    car: Mapped["Car"] = relationship(back_populates="policies")


class Claim(Base):
    __tablename__ = "claim"
    __table_args__ = (
        Index("idx_claim_car_date", "car_id", "claim_date"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    car_id: Mapped[int] = mapped_column(ForeignKey("car.id", ondelete="CASCADE"), nullable=False)
    claim_date: Mapped[date] = mapped_column(Date, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    amount: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    car: Mapped["Car"] = relationship(back_populates="claims")