from repository import PaymentDetailsRepo
from schemas import CreatePaymentDetailsReq, GetPaymentDetailsByCountryReq
from utils import check_user_sub, generate_ref
from . import WorkerService, UserService, GroupService
from services.base_service import BaseService, ServiceResult


class PaymentDetailsService(BaseService):
    def __init__(self, worker_service: WorkerService, payment_details_repo: PaymentDetailsRepo, user_service: UserService, group_service: GroupService):
        super().__init__()
        self._payment_details_repo = payment_details_repo
        self._worker_service = worker_service
        self._user_service = user_service
        self._group_service = group_service

    async def create_payment_details(self, req: CreatePaymentDetailsReq):
        try:
            owner_result = await self._worker_service.is_worker_admin(req.user_id)
            if owner_result.data is None:
                return ServiceResult.failure("Owner not found or worker isn't admin")
            owner = owner_result.data
            is_sub_active = await check_user_sub(req.user_id, owner)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            payment_details = await self._payment_details_repo.create_payment_details(req, owner)
            return ServiceResult.success(payment_details)

        except Exception as e:
            return ServiceResult.failure(f"Internal error: {str(e)}")

    async def delete_payment_details(self, payment_id: int, user_id: int):
        try:
            owner_result = await self._worker_service.is_worker_admin(user_id)
            if owner_result.data is None:
                return ServiceResult.failure("Owner not found or worker isn't admin")
            owner = owner_result.data
            is_sub_active = await check_user_sub(user_id, owner)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            deleted = await self._payment_details_repo.delete_by_id_and_owner(
                payment_id=payment_id,
                owner_id=owner.telegram_id
            )
            if not deleted:
                return ServiceResult.failure("Payment details not found or you don't have permission to delete it")
            return ServiceResult.success({"message": "Payment details successfully deleted", "id": payment_id})
        except Exception as e:
            return ServiceResult.failure(f"Internal error: {str(e)}")

    async def get_available_countries(self, user_id: int):
        try:
            worker_owner_result = await self._worker_service.get_worker_owner(user_id)
            if not worker_owner_result.data:
                owner_id = user_id
            else:
                owner_id = worker_owner_result.data.telegram_id
            user_result = await self._user_service.get_user_by_id(owner_id)  # предполагаю, что UserService есть
            if not user_result.data:
                return ServiceResult.failure("Owner not found")
            owner = user_result.data
            is_sub_active = await check_user_sub(owner_id, owner)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            countries = await self._payment_details_repo.get_available_countries()
            return ServiceResult.success(countries)
        except Exception as e:
            return ServiceResult.failure(f"Internal error: {str(e)}")

    async def get_payment_details_by_country(self, req: GetPaymentDetailsByCountryReq):
        try:
            worker_owner_result = await self._worker_service.get_worker_owner(req.user_id)
            if not worker_owner_result.data:
                owner_id = req.user_id
            else:
                owner_id = worker_owner_result.data.telegram_id
            user_result = await self._user_service.get_user_by_id(owner_id)
            if not user_result.data:
                return ServiceResult.failure("Owner not found")
            owner = user_result.data
            is_sub_active = await check_user_sub(owner_id, owner)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            payments = await self._payment_details_repo.get_by_country(req.country_code)
            return ServiceResult.success(payments)
        except Exception as e:
            return ServiceResult.failure(f"Internal error: {str(e)}")

    async def get_all_payment(self, user_id: int):
        try:
            worker_owner_result = await self._worker_service.get_worker_owner(user_id)
            owner_id = worker_owner_result.data.telegram_id if worker_owner_result.data else user_id

            user_result = await self._user_service.get_user_by_id(owner_id)
            if not user_result.data:
                return ServiceResult.failure("Owner not found")

            owner = user_result.data
            is_sub_active = await check_user_sub(owner_id, owner)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")
            return ServiceResult.success(owner.payments_details)
        except Exception as e:
            return ServiceResult.failure(f"Internal error: {str(e)}")

    async def get_cheque(self, payment_id: int, user_id: int, group_id: int):
        try:
            worker_owner_result = await self._worker_service.get_worker_owner(user_id)
            owner_id = worker_owner_result.data.telegram_id if worker_owner_result.data else user_id

            user_result = await self._user_service.get_user_by_id(owner_id)
            if not user_result.data:
                return ServiceResult.failure("Owner not found")

            owner = user_result.data
            is_sub_active = await check_user_sub(owner_id, owner)
            if not is_sub_active:
                return ServiceResult.failure("Your subscribe was ended or you are not in owner workers")

            # Проверка группы
            group_result = await self._group_service.get_group_by_id(group_id)
            if not group_result.is_success or not group_result.data:
                return ServiceResult.failure("Group not found or access denied")

            group = group_result.data
            if group.owner_id != owner.telegram_id:
                return ServiceResult.failure("Group not found or access denied")

            # Получаем платёжные данные
            payment = await self._payment_details_repo.get_by_id(payment_id)
            if not payment or payment.owner_id != owner.telegram_id:
                return ServiceResult.failure("Payment details not found or no permission")

            # Генерация Ref
            team_name = (group.name or "TEAM").strip().upper()

            ref_value = generate_ref(
                ref_type=payment.type_of_ref,  # передаём как есть (строка или Enum)
                recipient=payment.recipient,
                team=team_name,
                payment_id=payment_id
            )

            return ServiceResult.success({
                "payment_id": payment.id,
                "recipient": payment.recipient,
                "iban": payment.iban,
                "bic": payment.bic,
                "address": payment.address,
                "bank": payment.bank,
                "bank_address": payment.bank_address,
                "type_of_ref": str(payment.type_of_ref),  # безопасно приводим к строке
                "ref": ref_value,
                "group_name": group.name,
            })

        except Exception as e:
            return ServiceResult.failure(f"Internal error: {str(e)}")