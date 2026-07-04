from datetime import datetime
from typing import Optional

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from repository import AccountRepository, UserRepository, WorkerRepository
from schemas import CreateAccountReq, EditLastAccountReq
from services import AccountService, WorkerService, UserService

account_router = APIRouter()

async def get_account_service(session: AsyncSession = Depends(get_db)) -> AccountService:
    return AccountService(AccountRepository(session), WorkerService(UserService(UserRepository(session)), WorkerRepository(session)), UserService(UserRepository(session)))

def handle_service_result(result):
    if result.is_success:
        return result.data
    # status_code = USER_ERROR_STATUS_MAP.get(result.error, status.HTTP_500_INTERNAL_SERVER_ERROR)
    raise HTTPException(status_code=500, detail=result.error)

@account_router.post("/")
async def create_account(req: CreateAccountReq, service: AccountService = Depends(get_account_service)):
    result = await service.create_account(req.user_id, req.accounts, req.is_start_of_day, req.created_at)
    return handle_service_result(result)

@account_router.get("/last-accounts/{user_id}")
async def get_last_accounts(user_id: int, service: AccountService = Depends(get_account_service)):
    result = await service.get_last_accounts(user_id)
    return handle_service_result(result)

@account_router.put("/")
async def day_start(user_id: int, service: AccountService = Depends(get_account_service)):
    result = await service.day_start(user_id)
    return handle_service_result(result)

@account_router.put("/edit-last-account/")
async def edit_last_account(req: EditLastAccountReq, service: AccountService = Depends(get_account_service)):
    result = await service.edit_last_account(req.user_id, req.accounts)
    return handle_service_result(result)

@account_router.get("/week-accounts/{user_id}")
async def get_week_accounts(
    user_id: int,
    start_date: Optional[datetime] = None,  # если не передать — берём последние 7 дней
    service: AccountService = Depends(get_account_service)
):
    result = await service.get_week_accounts(user_id, start_date)
    return handle_service_result(result)