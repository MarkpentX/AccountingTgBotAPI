from sqlalchemy import select, desc, update
from sqlalchemy.orm import selectinload

from database.models import GroupModel, ShiftModel, TransactionModel
from .base_repo import BaseRepo

class ShiftRepository(BaseRepo):
    def __init__(self, db_session):
        super().__init__(db_session)

    async def create_shift(self, group: GroupModel):
        shift = ShiftModel(group=group)

        self._db_session.add(shift)
        await self._db_session.flush()

        await self._db_session.execute(
            update(TransactionModel)
            .where(TransactionModel.group_id == group.group_id)
            .values(shift_id=shift.id, group_id=None)
        )

        await self._db_session.commit()
        return shift

    async def get_last_shifts(self, group_id: int, limit: int):
        result = await self._db_session.execute(
            select(ShiftModel)
            .options(selectinload(ShiftModel.transactions))
            .where(ShiftModel.group_id == group_id)
            .order_by(desc(ShiftModel.id))
            .limit(limit)
        )

        return result.scalars().all()