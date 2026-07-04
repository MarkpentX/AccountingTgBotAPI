from sqlalchemy import BIGINT, ForeignKey, BOOLEAN, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

class WorkerModel(Base):
    __tablename__ = "worker_table"

    telegram_id: Mapped[int] = mapped_column(BIGINT, primary_key=True)
    language: Mapped[str | None] = mapped_column(String, nullable=True)
    is_admin: Mapped[bool] = mapped_column(BOOLEAN, default=False)
    owner_id: Mapped[int] = mapped_column(ForeignKey("user_table.telegram_id"))
    owner: Mapped["UserModel"] = relationship(back_populates="workers")
