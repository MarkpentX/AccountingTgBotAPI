from typing import List

from sqlalchemy import BIGINT, ForeignKey, String
from sqlalchemy.orm import mapped_column, Mapped, relationship

from .base import Base


class GroupModel(Base):
    __tablename__ = 'group_table'

    group_id: Mapped[int] = mapped_column(BIGINT, primary_key=True)
    language: Mapped[str] = mapped_column(String, primary_key=True)
    name: Mapped[str] = mapped_column(String)
    currencies: Mapped[List["CurrencyModel"]] = relationship(back_populates="group")
    owner_id: Mapped[int] = mapped_column(ForeignKey("user_table.telegram_id"))
    owner: Mapped["UserModel"] = relationship(back_populates="groups")
    transactions: Mapped[List["TransactionModel"]] = relationship(
        back_populates="group"
    )

    shifts: Mapped[List["ShiftModel"]] = relationship(
        back_populates="group"
    )
    checks: Mapped[list["CheckModel"]] = relationship(
        "CheckModel",
        back_populates="group",
        cascade="all, delete-orphan"
    )