from repository.currency_repo import CurrencyRepository
from schemas import CreateCurrencyRequest
from services import GroupService
from services.base_service import BaseService, ServiceResult
from utils import check_user_sub
from utils.currency_conversion import get_usd_ask_rate


class CurrencyService(BaseService):
    def __init__(self, currency_repository: CurrencyRepository, group_service: GroupService):
        super().__init__()
        self._group_service = group_service
        self._currency_repository = currency_repository

    async def create_currency(self, req: CreateCurrencyRequest) -> ServiceResult:
        try:
            group_result = await self._group_service.get_group_by_id(req.group_id)
            if not group_result.is_success:
                return ServiceResult.failure("Group not found")

            group = group_result.data
            is_sub_active = await check_user_sub(req.user_id, group.owner)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            print(group.owner.workers)
            if not req.to_usdt:
                # to_usdt = get_usd_ask_rate(req.name)
                currency = await self._currency_repository.create_currency(req.name, req.commission, None, group)
            else:
                currency = await self._currency_repository.create_currency(req.name, req.commission, req.to_usdt, group)
            return ServiceResult.success(currency)
        except Exception as e:
            return ServiceResult.failure(str(e))

    async def delete_currency(self, user_id: int, group_id: int, currency_id: int):
        try:
            group_result = await self._group_service.get_group_by_id(group_id)
            if not group_result.is_success:
                return ServiceResult.failure("Group not found")

            group = group_result.data
            is_sub_active = await check_user_sub(user_id, group.owner)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            result = await self._currency_repository.delete_currency(group_id, currency_id)
            return ServiceResult.success(result)
        except Exception as e:
            return ServiceResult.failure(str(e))
