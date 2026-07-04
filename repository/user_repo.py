from datetime import datetime

from sqlalchemy import select
from sqlalchemy.orm import selectinload

from database.models import UserModel, GroupModel
from .base_repo import BaseRepo

class UserRepository(BaseRepo):
    def __init__(self, db_session):
        super().__init__(db_session)

    async def get_user_by_id(self, telegram_id: int) -> type[UserModel] | None:
        result = await self._db_session.execute(
            select(UserModel)
            .where(UserModel.telegram_id == telegram_id)
            .options(
                selectinload(UserModel.workers),
                selectinload(UserModel.accounts),
                selectinload(UserModel.payments_details),
                selectinload(UserModel.groups)
                .selectinload(GroupModel.checks)
            )
        )

        return result.scalar_one_or_none()

    async def get_or_create_user(self, telegram_id: int, sub_end: datetime, language: str) -> UserModel:
        user = await self.get_user_by_id(telegram_id)
        if user:
            return user
        user = UserModel(
            telegram_id=telegram_id,
            sub_end=sub_end,
            language=language,
            # workers=[]
        )
        self._db_session.add(
            user
        )
        await self._db_session.commit()
        return user

    async def add_worker(self, worker_id: int, user: UserModel) -> UserModel:
        user.workers.append(worker_id)
        await self._db_session.commit()
        return user
    
    async def delete_worker(self, worker_id: int, user: UserModel) -> UserModel:
        user.workers.remove(worker_id)
        await self._db_session.commit()
        return user

    async def renew_subscription(self, sub_end: datetime, user: UserModel) -> UserModel:
        user.sub_end = sub_end
        await self._db_session.commit()
        await self._db_session.refresh(user)
        return user

    async def add_slot(self, slot_count: int, user: UserModel) -> UserModel:
        user.available_slots += slot_count
        await self._db_session.commit()
        await self._db_session.refresh(user)
        return user

    async def edit_language(self, language: str, user: UserModel) -> UserModel:
        user.language = language
        await self._db_session.commit()
        await self._db_session.refresh(user)
        return user