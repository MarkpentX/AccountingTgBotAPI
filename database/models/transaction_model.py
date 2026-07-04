from datetime import datetime
from typing import Optional

from sqlalchemy import BIGINT, DATETIME, Column, ForeignKey, DateTime, Float, Boolean, String
from sqlalchemy.orm import mapped_column, Mapped, relationship

from .base import Base


class TransactionModel(Base):
    __tablename__ = 'transaction_table'

    id: Mapped[int] = mapped_column(primary_key=True)
    created_at: Mapped[datetime] = mapped_column(DateTime)
    amount_in_usdt: Mapped[float] = mapped_column(Float)
    amount_in_currency: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    currency_name: Mapped[str] = mapped_column(String)
    is_issued: Mapped[bool] = mapped_column(Boolean)
    is_minus: Mapped[bool] = mapped_column(Boolean)

    group_id: Mapped[int | None] = mapped_column(
        ForeignKey("group_table.group_id"),
        nullable=True
    )

    shift_id: Mapped[int | None] = mapped_column(
        ForeignKey("shift_model.id"),
        nullable=True
    )

    group: Mapped["GroupModel"] = relationship(back_populates="transactions")
    shift: Mapped["ShiftModel"] = relationship(back_populates="transactions")