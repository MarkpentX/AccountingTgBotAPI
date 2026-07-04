from datetime import datetime

from sqlalchemy import Integer, String, Float, BigInteger, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class CheckModel(Base):
    __tablename__ = "checks"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    group_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "group_table.group_id",
            ondelete="CASCADE"
        )
    )

    name: Mapped[str] = mapped_column(String)
    amount: Mapped[float] = mapped_column(Float)
    created_at: Mapped[datetime] = mapped_column(DateTime)
    currency: Mapped[str] = mapped_column(String)
    data: Mapped[str] = mapped_column(String)

    ref: Mapped[str] = mapped_column(String)
    recipient: Mapped[str] = mapped_column(String)
    iban: Mapped[str] = mapped_column(String)
    type: Mapped[str] = mapped_column(String)

    group: Mapped["GroupModel"] = relationship(
        "GroupModel",
        back_populates="checks"
    )