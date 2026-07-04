from datetime import datetime
from unittest import result

from database.models import UserModel
from repository import UserRepository
from schemas import AccountResponse
from services.base_service import BaseService, ServiceResult
from utils import check_user_sub

class UserService(BaseService):
    def __init__(self, repository: UserRepository):
        super().__init__()
        self._repository = repository

    async def get_user_by_id(self, telegram_id: int):
        try:
            user = await self._repository.get_user_by_id(telegram_id)
            if user:
                return ServiceResult.success(user)
            return ServiceResult.failure("User not found")
        except Exception as e:
            print("Error in get_or_create_user error: {}".format(e))
            return ServiceResult.failure(str(e))

    async def get_or_create_user(self, telegram_id: int, sub_end: datetime, language: str) -> UserModel:
        try:
            result = await self._repository.get_or_create_user(telegram_id, sub_end, language)
            return ServiceResult.success(result)
        except Exception as e:
            print("Error in get_or_create_user error: {}".format(e))
            return ServiceResult.failure(str(e))

    async def get_last_accounts(self, owner: UserModel):
        try:
            accounts = sorted(
                owner.accounts,
                key=lambda a: a.id,
                reverse=True
            )[:2]
            response_list = []
            for acc in accounts:
                response_list.append(
                    AccountResponse(
                        id=acc.id,
                        accounts=acc.accounts,
                        is_start_of_day=acc.is_start_of_day,
                    )
                )
            return ServiceResult.success(response_list)
        except Exception as e:
            print(f"Error in get_last_accounts: {e}")
            return ServiceResult.failure(str(e))

    async def get_user_workers(self, telegram_id: int) -> list[int]:
        try:
            user = await self.get_user_by_id(telegram_id)
            if user is None:
                return ServiceResult.failure("User not found")
            return ServiceResult.success(user.data.workers)
        except Exception as e:
            print("Error in get_user_workers error: {}".format(e))
            return ServiceResult.failure(str(e))

    async def renew_subscription(self, telegram_id: int, sub_end: datetime):
        try:
            user = await self.get_user_by_id(telegram_id)
            if user is None:
                return ServiceResult.failure("User not found")
            result = await self._repository.renew_subscription(sub_end, user.data)
            return ServiceResult.success(result)
        except Exception as e:
            print("Error in renew_subscription error: {}".format(e))
            return ServiceResult.failure(str(e))

    async def add_slot(self, telegram_id: int, slot_count: int):
        try:
            user = await self.get_user_by_id(telegram_id)
            if user is None:
                return ServiceResult.failure("User not found")
            is_sub_active = await check_user_sub(telegram_id, user.data)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            result = await self._repository.add_slot(slot_count, user.data)
            return ServiceResult.success(result)
        except Exception as e:
            print("Error in renew_subscription error: {}".format(e))
            return ServiceResult.failure(str(e))

    async def edit_language(self, telegram_id: int, language: str):
        try:
            user = await self.get_user_by_id(telegram_id)
            if user is None:
                return ServiceResult.failure("User not found")
            result = await self._repository.edit_language(language, user.data)
            return ServiceResult.success(result)
        except Exception as e:
            return ServiceResult.failure(str(e))
