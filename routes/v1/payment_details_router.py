from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from repository import PaymentDetailsRepo, UserRepository, WorkerRepository, GroupRepository
from schemas import CreatePaymentDetailsReq, DeletePaymentDetailsReq, GetPaymentDetailsByCountryReq, GetAccountReq
from services import PaymentDetailsService, WorkerService, UserService, GroupService

payment_details_router = APIRouter()

async def get_payment_service(session: AsyncSession = Depends(get_db)) -> PaymentDetailsService:
    return PaymentDetailsService(WorkerService(UserService(UserRepository(session)), WorkerRepository(session)), PaymentDetailsRepo(session), UserService(UserRepository(session)), GroupService(GroupRepository(session), UserService(UserRepository(session))))

def handle_service_result(result):
    if result.is_success:
        return result.data
    # status_code = USER_ERROR_STATUS_MAP.get(result.error, status.HTTP_500_INTERNAL_SERVER_ERROR)
    raise HTTPException(status_code=500, detail=result.error)

@payment_details_router.post("/")
async def create_payment_details(req: CreatePaymentDetailsReq, service: PaymentDetailsService = Depends(get_payment_service)):
    result = await service.create_payment_details(req)
    return handle_service_result(result)

@payment_details_router.delete("/")
async def delete_payment_details(req: DeletePaymentDetailsReq, service: PaymentDetailsService = Depends(get_payment_service)):
    result = await service.delete_payment_details(req.payment_id, req.user_id)
    return handle_service_result(result)

@payment_details_router.post("/countries/{user_id}")   # POST вместо GET, чтобы принимать тело
async def get_available_countries(user_id: int,service: PaymentDetailsService = Depends(get_payment_service)):
    result = await service.get_available_countries(user_id)
    return handle_service_result(result)

@payment_details_router.post("/by-country")
async def get_payment_details_by_country(req: GetPaymentDetailsByCountryReq, service: PaymentDetailsService = Depends(get_payment_service)):
    result = await service.get_payment_details_by_country(req)
    return handle_service_result(result)

@payment_details_router.get('/{user_id}')
async def get_all_payment(user_id: int, service: PaymentDetailsService = Depends(get_payment_service)):
    result = await service.get_all_payment(user_id)
    return handle_service_result(result)

@payment_details_router.post("/cheque")
async def get_cheque(req: GetAccountReq, service: PaymentDetailsService = Depends(get_payment_service)):
    result = await service.get_cheque(
        payment_id=req.payment_id,
        user_id=req.user_id,
        group_id=req.group_id
    )
    return handle_service_result(result)

