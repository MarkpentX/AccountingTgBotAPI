from typing import Optional
from sqlalchemy import BIGINT, ForeignKey, BOOLEAN
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql.sqltypes import String
from .base import Base

class PaymentDetailsModel(Base):
    __tablename__ = "payment_details_table"

    id: Mapped[int] = mapped_column(primary_key=True)
    recipient: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    iban: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    bic: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    address: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    bank: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    bank_address: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    type_of_ref: Mapped[str] = mapped_column(String)
    owner_id: Mapped[int] = mapped_column(ForeignKey("user_table.telegram_id"))
    owner: Mapped["UserModel"] = relationship(back_populates="payments_details")