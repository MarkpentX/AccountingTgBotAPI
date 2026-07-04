from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from repository import CheckRepository, UserRepository, GroupRepository, WorkerRepository
from schemas import CreateCheckReq, DeleteCheckReq, EditCheckTypeReq, EditCheckTypeByIdReq, DeleteCheckByIdReq, \
    EditCheckRefReq
from services import CheckService, UserService, GroupService, WorkerService

check_router = APIRouter()

async def get_check_service(session: AsyncSession = Depends(get_db)) -> CheckService:
    return CheckService(CheckRepository(session), UserService(UserRepository(session)), GroupService(GroupRepository(session), UserService(UserRepository(session))), WorkerService(UserService(UserRepository(session)), WorkerRepository(session)))

def handle_service_result(result):
    if result.is_success:
        return result.data
    # status_code = USER_ERROR_STATUS_MAP.get(result.error, status.HTTP_500_INTERNAL_SERVER_ERROR)
    raise HTTPException(status_code=500, detail=result.error)

@check_router.post("/")
async def create_check(req: CreateCheckReq, service: CheckService = Depends(get_check_service)):
    result = await service.create_check(req)
    return handle_service_result(result)

@check_router.put("/")
async def edit_check_type(req: EditCheckTypeReq, service: CheckService = Depends(get_check_service)):
    result = await service.edit_check_type(req.user_id, req.group_id, req.check_id, req.type)
    return handle_service_result(result)

@check_router.put("/edit-ref")
async def edit_check_ref(req: EditCheckRefReq, service: CheckService = Depends(get_check_service)):
    result = await service.edit_check_ref(req)
    return handle_service_result(result)

@check_router.put("/by-check-id")
async def edit_check_type_by_check_id(
    req: EditCheckTypeByIdReq,
    service: CheckService = Depends(get_check_service)
):
    result = await service.edit_check_type_by_check_id(
        req.user_id,
        req.check_id,
        req.type
    )
    return handle_service_result(result)

@check_router.delete("/delete-check")
async def delete_check(req: DeleteCheckReq, service: CheckService = Depends(get_check_service)):
    result = await service.delete_check(req.user_id, req.group_id, req.check_id)
    return handle_service_result(result)

@check_router.delete("/check-by-id")
async def delete_check_by_check_id(req: DeleteCheckByIdReq, service: CheckService = Depends(get_check_service)):
    result = await service.delete_check_by_check_id(req.user_id, req.check_id)
    return handle_service_result(result)

@check_router.get("/get-command-checks/{user_id}")
async def get_command_checks(user_id: int, service: CheckService = Depends(get_check_service)):
    result = await service.get_command_checks(user_id)
    return handle_service_result(result)