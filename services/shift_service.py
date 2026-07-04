from repository import ShiftRepository
from services import GroupService
from services.base_service import BaseService, ServiceResult
from utils import check_user_sub


class ShiftService(BaseService):
    def __init__(self, shift_repository: ShiftRepository, group_service: GroupService):
        super().__init__()
        self._group_service = group_service
        self._shift_repository = shift_repository

    async def create_shift(self, user_id: int, group_id: int):
        try:
            group_result = await self._group_service.get_group_by_id(group_id)
            if not group_result.is_success:
                return ServiceResult.failure("Group not found")
            group = group_result.data
            is_sub_active = await check_user_sub(user_id, group.owner)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            result = await self._shift_repository.create_shift(group)
            return ServiceResult.success(result)
        except Exception as e:
            print(e)
            return ServiceResult.failure(str(e))

    async def get_last_shifts(self, user_id: int, group_id: int, limit: int):
        try:
            group_result = await self._group_service.get_group_by_id(group_id)
            if not group_result.is_success:
                return ServiceResult.failure("Group not found")
            group = group_result.data
            is_sub_active = await check_user_sub(user_id, group.owner)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            result = await self._shift_repository.get_last_shifts(group_id, limit)
            return ServiceResult.success(result)
        except Exception as e:
            print(e)
            return ServiceResult.failure(str(e))