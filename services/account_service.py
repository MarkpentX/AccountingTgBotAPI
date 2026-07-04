from datetime import datetime, timedelta
from typing import Optional
from unittest import result

from database.models import UserModel, AccountModel
from repository import AccountRepository
from schemas import AccountResponse
from services import WorkerService, UserService
from services.base_service import BaseService, ServiceResult
from utils import check_user_sub

class AccountService(BaseService):
    def __init__(self, account_repository: AccountRepository, worker_service: WorkerService, user_service: UserService):
        super().__init__()
        self._account_repository = account_repository
        self._worker_service = worker_service
        self._user_service = user_service

    async def create_account(self, user_id: int, accounts: dict[str, float], is_start_of_day: bool, created_at: datetime):
        try:
            owner = await self._worker_service.is_worker_admin(user_id)
            if owner.data is None:
                return ServiceResult.failure("Owner not found or worker isn't admin")
            is_sub_active = await check_user_sub(user_id, owner.data)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            result = await self._account_repository.create_account(accounts, is_start_of_day, created_at, owner.data)
            return ServiceResult.success(AccountResponse.model_validate(result))
        except Exception as e:
            return ServiceResult.failure(str(e))

    async def get_last_accounts(self, user_id: int):
        try:
            owner = await self._worker_service.is_worker_admin(user_id)
            if owner.data is None:
                return ServiceResult.failure("Owner not found or worker isn't admin")
            is_sub_active = await check_user_sub(user_id, owner.data)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            result = await self._user_service.get_last_accounts(owner.data)
            return ServiceResult.success(result.data if result.is_success else None)
        except Exception as e:
            return ServiceResult.failure(str(e))

    async def get_last_account(self, user: UserModel) -> AccountModel | None:
        if not user.accounts:
            return ServiceResult.failure("You haven't last account yet")
        return sorted(user.accounts, key=lambda a: a.id, reverse=True)[0]

    async def day_start(self, user_id: int):
        try:
            owner = await self._worker_service.is_worker_admin(user_id)
            if owner.data is None:
                return ServiceResult.failure("Owner not found or worker isn't admin")
            is_sub_active = await check_user_sub(user_id, owner.data)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            last_account = await self.get_last_account(owner.data)
            if last_account is None:
                return ServiceResult.failure("You haven't last account yet")
            result = await self._account_repository.day_start(last_account)
            return ServiceResult.success(result)
        except Exception as e:
            return ServiceResult.failure(str(e))

    async def edit_last_account(self, user_id: int, accounts: dict[str, float]):
        try:
            owner = await self._worker_service.is_worker_admin(user_id)
            if owner.data is None:
                return ServiceResult.failure("Owner not found or worker isn't admin")
            is_sub_active = await check_user_sub(user_id, owner.data)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            last_account = await self.get_last_account(owner.data)
            if last_account is None:
                return ServiceResult.failure("You haven't last account yet")
            result = await self._account_repository.edit_last_account(last_account, accounts)
            return ServiceResult.success(result)
        except Exception as e:
            return ServiceResult.failure(str(e))

    async def get_week_accounts(self, user_id: int, start_date: Optional[datetime] = None):
        try:
            owner_result = await self._worker_service.is_worker_admin(user_id)
            if not owner_result.is_success or owner_result.data is None:
                return ServiceResult.failure("Owner not found or worker isn't admin")

            is_sub_active = await check_user_sub(user_id, owner_result.data)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")

            # Если дата не указана — берём последние 7 полных дней
            if start_date is None:
                today = datetime.now()
                start_date = (today - timedelta(days=7)).replace(
                    hour=0, minute=0, second=0, microsecond=0
                )
            else:
                start_date = start_date.replace(hour=0, minute=0, second=0, microsecond=0)

            end_date = start_date + timedelta(days=7)

            accounts = await self._account_repository.get_accounts_by_period(
                owner=owner_result.data,
                start_date=start_date,
                end_date=end_date
            )

            # Группируем по дням (удобно для фронта)
            from collections import defaultdict
            accounts_by_day = defaultdict(list)

            for acc in accounts:
                day_key = acc.created_at.date().isoformat()  # '2026-06-29'
                accounts_by_day[day_key].append(AccountResponse.model_validate(acc))

            return ServiceResult.success({
                "accounts": [AccountResponse.model_validate(acc) for acc in accounts],  # все записи подряд
                "accounts_by_day": dict(accounts_by_day),  # сгруппированные по дням
                "period": {
                    "start": start_date.isoformat(),
                    "end": end_date.isoformat(),
                    "days_count": 7
                },
                "total_records": len(accounts)
            })

        except Exception as e:
            return ServiceResult.failure(str(e))