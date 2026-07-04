from array import ArrayType
from typing import List

from sqlalchemy import ForeignKey
from sqlalchemy.orm import mapped_column, Mapped, relationship

from . import TransactionModel
from .base import Base

class ShiftModel(Base):
    __tablename__ = "shift_model"
    id: Mapped[int] = mapped_column(primary_key=True)

    transactions: Mapped[List["TransactionModel"]] = relationship(
        back_populates="shift"
    )
    group_id: Mapped[int] = mapped_column(
        ForeignKey("group_table.group_id")
    )
    group: Mapped["GroupModel"] = relationship(
        back_populates="shifts"
    )