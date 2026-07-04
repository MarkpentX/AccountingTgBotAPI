from repository import CheckRepository
from schemas import CreateCheckReq, EditCheckRefReq
from .user_service import UserService
from .group_service import GroupService
from .worker_service import WorkerService
from services.base_service import BaseService, ServiceResult
from utils import check_user_sub

class CheckService(BaseService):
    def __init__(self, check_repository: CheckRepository, user_service: UserService, group_service: GroupService, worker_service: WorkerService):
        super().__init__()
        self._check_repository = check_repository
        self._group_service = group_service
        self._user_service = user_service
        self._worker_service = worker_service

    async def create_check(self, req: CreateCheckReq):
        try:
            group = await self._group_service.get_group_by_id(req.group_id)
            is_sub_active = await check_user_sub(req.user_id, group.data.owner)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            group = await self._group_service.get_group_by_id(req.group_id)
            result = await self._check_repository.create_check(req, group.data)
            return ServiceResult.success(result)
        except Exception as e:
            return ServiceResult.failure(str(e))

    async def edit_check_type(self, user_id: int, group_id: int, check_id: int, type: str):
        try:
            group = await self._group_service.get_group_by_id(group_id)
            is_sub_active = await check_user_sub(user_id, group.data.owner)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            for i in group.data.checks:
                if i.id == check_id:
                    result = await self._check_repository.edit_check_type(check_id, type)
                    return ServiceResult.success(result)
            return ServiceResult.failure("Check not found")
        except Exception as e:
            return ServiceResult.failure(str(e))

    async def delete_check_by_check_id(self, user_id: int, check_id: int):
        try:
            worker_owner_result = await self._worker_service.get_worker_owner(user_id)
            if not worker_owner_result.data:
                owner_id = user_id
            else:
                owner_id = worker_owner_result.data.telegram_id

            user_result = await self._user_service.get_user_by_id(owner_id)
            if not user_result.data:
                return ServiceResult.failure("Owner not found")

            is_sub_active = await check_user_sub(owner_id, user_result.data)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            checks = [check for group in user_result.data.groups for check in group.checks]
            for i in checks:
                if i.id == check_id:
                    result = await self._check_repository.delete_check(check_id)
                    return ServiceResult.success(result)
            return ServiceResult.failure("Check not found")
        except Exception as e:
            return ServiceResult.failure(str(e))

    async def delete_check(self, user_id: int, group_id: int, check_id: int):
            try:
                group = await self._group_service.get_group_by_id(group_id)
                is_sub_active = await check_user_sub(user_id, group.data.owner)
                if not is_sub_active:
                    return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
                for i in group.data.checks:
                    if i.id == check_id:
                        result = await self._check_repository.delete_check(check_id)
                        return ServiceResult.success(result)
            except Exception as e:
                return ServiceResult.failure(str(e))

    async def delete_all_checks(self, user_id: int, group_id: int):
        try:
            user = await self._user_service.get_user_by_id(user_id)
            group = await self._group_service.get_group_by_id(group_id)
            is_sub_active = await check_user_sub(user_id, user.data)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            if group not in user.data.groups:
                return ServiceResult.failure("Group not found")
            result = await self._check_repository.delete_all_checks(user_id)
            return ServiceResult.success(result)
        except Exception as e:
            return ServiceResult.failure(str(e))

    async def get_command_checks(self, user_id: int):
        try:
            worker_owner_result = await self._worker_service.get_worker_owner(user_id)
            if not worker_owner_result.data:
                owner_id = user_id
            else:
                owner_id = worker_owner_result.data.telegram_id

            user_result = await self._user_service.get_user_by_id(owner_id)
            if not user_result.data:
                return ServiceResult.failure("Owner not found")

            is_sub_active = await check_user_sub(owner_id, user_result.data)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")

            checks = [check for group in user_result.data.groups for check in group.checks]
            return ServiceResult.success(checks)

        except Exception as e:
            return ServiceResult.failure(str(e))

    async def edit_check_type_by_check_id(
            self,
            user_id: int,
            check_id: int,
            type: str
    ):
        try:
            worker_owner_result = await self._worker_service.get_worker_owner(user_id)
            if not worker_owner_result.data:
                owner_id = user_id
            else:
                owner_id = worker_owner_result.data.telegram_id

            user_result = await self._user_service.get_user_by_id(owner_id)
            if not user_result.data:
                return ServiceResult.failure("Owner not found")

            is_sub_active = await check_user_sub(owner_id, user_result.data)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")

            is_sub_active = await check_user_sub(user_id, user_result.data)
            if not is_sub_active:
                return ServiceResult.failure(
                    "Your subscribe was ended or you are not in owner workers"
                )

            for group in user_result.data.groups:
                for check in group.checks:
                    if check.id == check_id:
                        result = await self._check_repository.edit_check_type(
                            check_id,
                            type
                        )
                        return ServiceResult.success(result)

            return ServiceResult.failure(
                "Check not found or does not belong to owner"
            )

        except Exception as e:
            return ServiceResult.failure(str(e))

    async def edit_check_ref(self, req: EditCheckRefReq):
        try:
            # Проверка прав: владелец или worker владельца
            worker_owner_result = await self._worker_service.get_worker_owner(req.user_id)
            owner_id = req.user_id if not worker_owner_result.data else worker_owner_result.data.telegram_id

            user_result = await self._user_service.get_user_by_id(owner_id)
            if not user_result.data:
                return ServiceResult.failure("Owner not found")

            is_sub_active = await check_user_sub(owner_id, user_result.data)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")

            # Проверяем, что чек существует и принадлежит владельцу
            check_found = False
            for group in user_result.data.groups:
                for check in group.checks:
                    if check.id == req.check_id:
                        check_found = True
                        break
                if check_found:
                    break

            if not check_found:
                return ServiceResult.failure("Check not found or does not belong to owner")

            # Обновляем только ref
            result = await self._check_repository.edit_check_ref(req.check_id, req.ref)
            return ServiceResult.success(result)

        except Exception as e:
            return ServiceResult.failure(str(e))