from database.models import WorkerModel
from repository import WorkerRepository
from .user_service import UserService
from services.base_service import BaseService, ServiceResult
from utils import check_user_sub


class WorkerService(BaseService):
    def __init__(self, user_service: UserService, worker_repository: WorkerRepository):
        super().__init__()
        self._user_service = user_service
        self._worker_repository = worker_repository

    async def get_worker(self, worker_id: int) -> WorkerModel:
        try:
            worker = await self._worker_repository.get_worker(worker_id)
            if worker is None:
                return ServiceResult.failure("Worker not found")
            return ServiceResult.success(worker)
        except Exception as e:
            return ServiceResult.failure(str(e))

    async def get_worker_owner(self, worker_id: int):
        try:
            worker = await self._worker_repository.get_worker(worker_id)  
            if not worker:
                return ServiceResult.failure("Worker not found")

            return ServiceResult.success(worker.owner)

        except Exception as e:
            print(f"Error in get_worker_owner: {e}")
            return ServiceResult.failure(str(e))

    async def is_worker_admin(self, worker_id: int):
        owner = None
        worker_owner = await self.get_worker_owner(worker_id)
        if worker_owner.data is None:
            owner = await self._user_service.get_user_by_id(worker_id)
            print(worker_owner)
            print("aaa")
        else:
            worker = await self._worker_repository.get_worker(worker_id)
            print(worker)
            if worker.is_admin:
                owner = await self._user_service.get_user_by_id(worker_owner.data.telegram_id)
                print(owner)
            else:
                return ServiceResult.failure("Worker isn't admin")
        print(owner)
        if owner.data is None:
            return ServiceResult.failure("Owner not found")
        return owner

    async def add_worker(self, worker_id: int, owner_id: int, is_admin: bool) -> WorkerModel:
        try:
            owner = await self.is_worker_admin(owner_id)
            if owner.data is None:
                return ServiceResult.failure("Owner not found or worker isn't admin")
            is_sub_active = await check_user_sub(owner_id, owner.data)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            if owner.data.available_slots == 0:
                return ServiceResult.failure("Avalible slots is 0")
            result = await self._worker_repository.create_worker(worker_id, is_admin, owner.data)
            return ServiceResult.success(result)
        except Exception as e:
            print("Error in add_worker error: {}".format(e))
            return ServiceResult.failure(str(e))

    async def delete_worker(self, worker_id: int, owner_id: int) -> WorkerModel:
        try:
            owner = await self.is_worker_admin(owner_id)
            if owner.data is None:
                return ServiceResult.failure("Owner not found or worker isn't admin")
            is_sub_active = await check_user_sub(owner_id, owner.data)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            workers_id = []
            for worker in owner.data.workers:
                workers_id.append(worker.telegram_id)
            if worker_id not in workers_id:
                return ServiceResult.failure("Worker not found")

            result = await self._worker_repository.delete_worker(worker_id, owner)
            return ServiceResult.success(result)
        except Exception as e:
            print("Error in add_worker error: {}".format(e))
            return ServiceResult.failure(str(e))

    async def edit_language(self, telegram_id: int, language: str):
        try:
            worker = await self.get_worker(telegram_id)
            if worker is None:
                return ServiceResult.failure("User not found")
            result = await self._worker_repository.edit_language(language, worker.data)
            return ServiceResult.success(result)
        except Exception as e:
            return ServiceResult.failure(str(e))


