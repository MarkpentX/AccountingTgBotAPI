from sqlalchemy import select
from sqlalchemy.orm import selectinload
from database.models import UserModel, WorkerModel
from .base_repo import BaseRepo

class WorkerRepository(BaseRepo):
    def __init__(self, db_session):
        super().__init__(db_session)

    async def get_worker(self, worker_id: int):
        result = await self._db_session.execute(
            select(WorkerModel)
            .where(WorkerModel.telegram_id == worker_id)
            .options(selectinload(WorkerModel.owner))
        )
        worker = result.scalar_one_or_none()  # ← главное изменение

        if not worker:
            return None
        return worker

    async def create_worker(self, worker_id: int, is_admin: bool, user: UserModel):
        worker_result = await self.get_worker(worker_id)
        if worker_result:
            return worker_result
        user.available_slots -= 1
        worker = WorkerModel(
            telegram_id=worker_id,
            is_admin=is_admin,
            owner_id=user.telegram_id
        )
        self._db_session.add(worker)
        await self._db_session.commit()
        return worker

    async def delete_worker(self, worker_id: int, user: UserModel) -> bool:
        worker = await self._db_session.get(WorkerModel, worker_id)
        user.available_slots += 1
        if not worker:
            return False

        await self._db_session.delete(worker)
        await self._db_session.commit()
        return True

    async def edit_language(self, language: str, worker: WorkerModel) -> WorkerModel:
        worker.language = language
        await self._db_session.commit()
        await self._db_session.refresh(worker)
        return worker