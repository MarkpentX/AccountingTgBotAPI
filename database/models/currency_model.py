from typing import Optional

from sqlalchemy import ForeignKey, String, Float, Boolean
from sqlalchemy.orm import mapped_column, Mapped, relationship

from .base import Base


class CurrencyModel(Base):
    __tablename__ = 'currency_table'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String)
    group_id: Mapped[int] = mapped_column(ForeignKey("group_table.group_id"))
    to_usdt: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    commission: Mapped[float] = mapped_column(Float)
    # is_commission_minus: Mapped[bool] = mapped_column(Boolean)
    group: Mapped["GroupModel"] = relationship(back_populates="currencies")