from typing import Optional

from repository import GroupRepository
from services import UserService
from services.base_service import BaseService, ServiceResult
from utils import check_user_sub


class GroupService(BaseService):
    def __init__(self, group_repository: GroupRepository, user_service: UserService):
        super().__init__()
        self._group_repository = group_repository
        self._user_service = user_service

    async def get_group_by_id(self, group_id: int):
        try:
            group = await self._group_repository.get_group_by_id(group_id)
            if not group:
                return ServiceResult.failure("group not found")
            return ServiceResult.success(group)
        except Exception as e:
            print(f"Error in get_group_by_id error: {e}")
            return ServiceResult.failure(str(e))

    async def get_group_checks(self, user_id: int, group_id: int):
        try:
            group = await self.get_group_by_id(group_id)
            if not group.is_success:
                return ServiceResult.failure("Group not found")
            group = group.data
            is_sub_active = await check_user_sub(user_id, group.owner)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            return ServiceResult.success(group.checks)
        except Exception as e:
            print(f"Error in get_group_checks error: {e}")
            return ServiceResult.failure(str(e))

    async def get_group_transactions(self, group_id: int):
        try:
            group = await self._group_repository.get_group_by_id(group_id)
            if not group:
                return ServiceResult.failure("group not found")

            return ServiceResult.success(group.transactions)
        except Exception as e:
            return ServiceResult.failure(str(e))

    async def get_currencies(self, group_id: int):
        try:
            group = await self._group_repository.get_group_by_id(group_id)
            if not group:
                return ServiceResult.failure("group not found")

            return ServiceResult.success(group.currencies)
        except Exception as e:
            return ServiceResult.failure(str(e))

    async def get_or_create_group(self, group_id: int, owner_id: int, name: Optional[str], language: Optional[str]):
        try:
            user_result = await self._user_service.get_user_by_id(owner_id)
            if not user_result.is_success:
                return ServiceResult.failure("User not found")
            user = user_result.data
            group = await self._group_repository.get_group_by_id(group_id)
            if group:
                if group.owner_id != user.telegram_id:
                    return ServiceResult.failure(
                        "Group already exists for another user"
                    )
                return ServiceResult.success(group)
            if name is None:
                return ServiceResult.failure("Haven't provided a name")
            if language is None:
                return ServiceResult.failure("Haven't provided a language")
            group = await self._group_repository.get_or_create_group(
                group_id,
                name,
                language,
                user
            )
            return ServiceResult.success(group)
        except Exception as e:
            print(f"Error in get_or_create_group error: {e}")
            return ServiceResult.failure(str(e))

