from repository import GroupRepository, TransactionRepository
from schemas import CreateTransactionRequest
from services import UserService, GroupService
from services.base_service import BaseService, ServiceResult
from utils import check_user_sub
from utils.currency_conversion import get_usd_ask_rate


class TransactionService(BaseService):
    def __init__(self, transaction_repository: TransactionRepository, group_service: GroupService):
        super().__init__()
        self._group_service = group_service
        self._transaction_repository = transaction_repository

    async def create_transaction(self, req: CreateTransactionRequest):
        try:
            if req.currency_name is None:
                amount_in_currency = req.amount_in_currency or 0.0
                amount_in_usdt = amount_in_currency
                currency_name = "USDT"

            else:
                group_currencies = await self._group_service.get_currencies(req.group_id)

                amount_in_usdt = 0.0

                for item in group_currencies.data:
                    if item.name == req.currency_name:
                        if not item.to_usdt:
                            print("esss ser")
                            to_usdt = get_usd_ask_rate(item.name)
                            print(to_usdt)
                            convert = req.amount_in_currency / to_usdt
                            print(convert)
                            commission = convert / 100 * item.commission
                            amount_in_usdt = convert - commission
                            break
                        else:
                            print(item.to_usdt)
                            convert = req.amount_in_currency / item.to_usdt
                            commission = convert / 100 * item.commission
                            amount_in_usdt = convert - commission
                            break

                if amount_in_usdt == 0.0:
                    return ServiceResult.failure("No currency found")

                amount_in_currency = req.amount_in_currency
                currency_name = req.currency_name

            group_result = await self._group_service.get_group_by_id(req.group_id)

            if not group_result.is_success:
                return ServiceResult.failure("Group not found")

            group = group_result.data

            is_sub_active = await check_user_sub(req.user_id, group.owner)

            if not is_sub_active:
                return ServiceResult.failure(
                    "Your subscribe was ended or you are not in owner workers"
                )

            transaction = await self._transaction_repository.create_transaction(
                req.created_at,
                amount_in_usdt,
                amount_in_currency,
                currency_name,
                req.is_issued,
                req.is_minus,
                group
            )

            return ServiceResult.success(transaction)

        except Exception as e:
            return ServiceResult.failure(str(e))

    async def delete_group_transactions(self, user_id: int, group_id: int):
        try:
            group_result = await self._group_service.get_group_by_id(group_id)
            if not group_result.is_success:
                return ServiceResult.failure("Group not found")
            group = group_result.data
            is_sub_active = await check_user_sub(user_id, group.owner)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            result = await self._transaction_repository.delete_group_transactions(group_id)
            return ServiceResult.success(result)
        except Exception as e:
            return ServiceResult.failure(str(e))

    async def delete_transaction(self,user_id: int, group_id: int, transaction_id: int):
        try:
            group_result = await self._group_service.get_group_by_id(group_id)
            if not group_result.is_success:
                return ServiceResult.failure("Group not found")
            group = group_result.data
            is_sub_active = await check_user_sub(user_id, group.owner)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            result = await self._transaction_repository.delete_transaction(group_id, transaction_id)
            return ServiceResult.success(result)
        except Exception as e:
            return ServiceResult.failure(str(e))
