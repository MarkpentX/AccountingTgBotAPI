from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from repository import CurrencyRepository, GroupRepository, UserRepository
from schemas import CreateCurrencyRequest, DeleteCurrencyRequest
from services import CurrencyService, GroupService, UserService

currency_router = APIRouter()

async def get_currency_service(session: AsyncSession = Depends(get_db)) -> CurrencyService:
    return CurrencyService(CurrencyRepository(session), GroupService(GroupRepository(session), UserService(UserRepository(session))))

def handle_service_result(result):
    if result.is_success:
        return result.data
    # status_code = USER_ERROR_STATUS_MAP.get(result.error, status.HTTP_500_INTERNAL_SERVER_ERROR)
    raise HTTPException(status_code=500, detail=result.error)

@currency_router.post('/')
async def create_currency(req: CreateCurrencyRequest, service: CurrencyService = Depends(get_currency_service)):
    result = await service.create_currency(req)
    return handle_service_result(result)

@currency_router.delete("/")
async def delete_currency(req: DeleteCurrencyRequest, service: CurrencyService = Depends(get_currency_service)):
    result = await service.delete_currency(req.user_id, req.group_id, req.currency_id)
    return handle_service_result(result)