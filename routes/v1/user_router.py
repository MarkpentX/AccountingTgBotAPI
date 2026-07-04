from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from repository import UserRepository
from schemas import CreateUserRequest, AddWorkerRequest, DeleteWorkerRequest, RenewSubscriptionRequest, AddSlotRequest, \
    EditeUserLanguageRequest
from services import UserService

user_router = APIRouter()

async def get_user_service(session: AsyncSession = Depends(get_db)) -> UserService:
    return UserService(UserRepository(session))

def handle_service_result(result):
    if result.is_success:
        return result.data
    # status_code = USER_ERROR_STATUS_MAP.get(result.error, status.HTTP_500_INTERNAL_SERVER_ERROR)
    raise HTTPException(status_code=500, detail=result.error)

@user_router.post("/user")
async def get_or_create_user(req: CreateUserRequest, service: UserService = Depends(get_user_service)):
    result = await service.get_or_create_user(req.telegram_id, req.sub_end, req.language)
    return handle_service_result(result)

@user_router.put("/edit-language")
async def edit_language(req: EditeUserLanguageRequest, service: UserService = Depends(get_user_service)):
    result = await service.edit_language(req.telegram_id, req.language)
    return handle_service_result(result)

@user_router.get("/get-user/{telegram_id}")
async def get_user_by_id(telegram_id: int, service: UserService = Depends(get_user_service)):
    result = await service.get_user_by_id(telegram_id)
    return handle_service_result(result)

@user_router.get('/{telegram_id}')
async def get_user_worker(telegram_id: int, service: UserService = Depends(get_user_service)):
    result = await service.get_user_workers(telegram_id)
    return handle_service_result(result)

@user_router.put('/renew-subscription')
async def renew_subscription(req: RenewSubscriptionRequest, service: UserService = Depends(get_user_service)):
    result = await service.renew_subscription(req.telegram_id, req.sub_end)
    return handle_service_result(result)

@user_router.put("/add_slot")
async def add_slot(req: AddSlotRequest, service: UserService = Depends(get_user_service)):
    result = await service.add_slot(req.telegram_id, req.slot_count)
    return handle_service_result(result)
