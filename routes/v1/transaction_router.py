from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from repository import TransactionRepository, GroupRepository, UserRepository
from schemas import CreateTransactionRequest
from schemas.transaction_req import DeleteTransactionRequest, DeleteGroupTransRequest
from services import TransactionService, GroupService, UserService

transaction_router = APIRouter()

async def get_transaction_service(session: AsyncSession = Depends(get_db)) -> TransactionService:
    return TransactionService(TransactionRepository(session), GroupService(GroupRepository(session), UserService(UserRepository(session))))

def handle_service_result(result):
    if result.is_success:
        return result.data
    # status_code = USER_ERROR_STATUS_MAP.get(result.error, status.HTTP_500_INTERNAL_SERVER_ERROR)
    raise HTTPException(status_code=500, detail=result.error)

@transaction_router.post('/')
async def create_transaction(req: CreateTransactionRequest, service: TransactionService = Depends(get_transaction_service)):
    result = await service.create_transaction(req)
    return handle_service_result(result)

@transaction_router.delete("/{group_id}")
async def delete_group_transactions(req: DeleteGroupTransRequest, service: TransactionService = Depends(get_transaction_service)):
    result = await service.delete_group_transactions(req.user_id, req.group_id)
    return handle_service_result(result)

@transaction_router.delete("/")
async def delete_transaction(req: DeleteTransactionRequest, service: TransactionService = Depends(get_transaction_service)):
    result = await service.delete_transaction(req.user_id, req.group_id, req.transaction_id)
    return handle_service_result(result)

