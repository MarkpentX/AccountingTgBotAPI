from datetime import datetime
from sqlalchemy import JSON, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import mapped_column, Mapped, relationship
from .base import Base

class AccountModel(Base):
    __tablename__ = 'account_table'

    id: Mapped[int] = mapped_column(primary_key=True)
    created_at: Mapped[datetime] = mapped_column(DateTime)
    accounts: Mapped[dict[str, float]] = mapped_column(JSON, default=dict)
    is_start_of_day: Mapped[bool] = mapped_column(Boolean, default=True)

    owner_id: Mapped[int] = mapped_column(ForeignKey("user_table.telegram_id"))
    owner: Mapped["UserModel"] = relationship(back_populates="accounts")