from datetime import datetime
from typing import List
from sqlalchemy import BIGINT, DATETIME, INT, JSON, String
from sqlalchemy.orm import mapped_column, Mapped, relationship
from .base import Base

class UserModel(Base):
    __tablename__ = 'user_table'

    telegram_id: Mapped[int] = mapped_column(BIGINT, primary_key=True)
    language: Mapped[str] = mapped_column(String, primary_key=True)
    sub_end: Mapped[datetime] = mapped_column(DATETIME, nullable=True)
    groups: Mapped[List["GroupModel"]] = relationship(back_populates="owner")
    available_slots: Mapped[int] = mapped_column(INT, default=3, nullable=False)
    workers: Mapped[List["WorkerModel"]] = relationship(back_populates="owner")
    accounts: Mapped[List["AccountModel"]] = relationship(back_populates="owner")
    payments_details: Mapped[List["PaymentDetailsModel"]] = relationship(back_populates="owner")