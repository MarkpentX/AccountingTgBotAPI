from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from repository import UserRepository, WorkerRepository
from schemas import AddWorkerRequest, DeleteWorkerRequest, EditeWorkerLanguageRequest
from services import WorkerService, UserService

worker_router = APIRouter()

async def get_worker_service(session: AsyncSession = Depends(get_db)) -> WorkerService:
    return WorkerService(UserService(UserRepository(session)), WorkerRepository(session))

def handle_service_result(result):
    if result.is_success:
        return result.data
    # status_code = USER_ERROR_STATUS_MAP.get(result.error, status.HTTP_500_INTERNAL_SERVER_ERROR)
    raise HTTPException(status_code=500, detail=result.error)

@worker_router.get('/{telegram_id}')
async def get_worker(telegram_id: int, service: WorkerService = Depends(get_worker_service)):
    result = await service.get_worker(telegram_id)
    return handle_service_result(result)

@worker_router.post('/')
async def add_worker(req: AddWorkerRequest, service: WorkerService = Depends(get_worker_service)):
    result = await service.add_worker(req.telegram_id, req.owner_id, req.is_admin)
    return handle_service_result(result)

@worker_router.put("/edit-language")
async def edit_language(req: EditeWorkerLanguageRequest, service: WorkerService = Depends(get_worker_service)):
    result = await service.edit_language(req.telegram_id, req.language)
    return handle_service_result(result)

@worker_router.delete('/')
async def delete_worker(req: DeleteWorkerRequest, service: WorkerService = Depends(get_worker_service)):
    result = await service.delete_worker(req.telegram_id, req.owner_id)
    return handle_service_result(result)
