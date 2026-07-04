from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from repository import GroupRepository, UserRepository
from schemas import CreateGroupRequest, GetGroupChecksRequest
from services import GroupService, UserService

group_router = APIRouter()

async def get_group_service(session: AsyncSession = Depends(get_db)) -> GroupService:
    return GroupService(GroupRepository(session), UserService(UserRepository(session)))

def handle_service_result(result):
    if result.is_success:
        return result.data
    # status_code = USER_ERROR_STATUS_MAP.get(result.error, status.HTTP_500_INTERNAL_SERVER_ERROR)
    raise HTTPException(status_code=500, detail=result.error)

@group_router.post("/")
async def get_or_create_group(req: CreateGroupRequest, service: GroupService = Depends(get_group_service)):
    result = await service.get_or_create_group(req.group_id, req.owner_id, req.name, req.language)
    return handle_service_result(result)

@group_router.get("/group-checks")
async def get_group_checks(
    user_id: int,
    group_id: int,
    service: GroupService = Depends(get_group_service)
):
    result = await service.get_group_checks(user_id, group_id)
    return handle_service_result(result)

@group_router.get("/transactions/{group_id}")
async def get_transactions(group_id: int, service: GroupService = Depends(get_group_service)):
    result = await service.get_group_transactions(group_id)
    return handle_service_result(result)

@group_router.get("/currencies/{group_id}")
async def get_currencies(group_id: int, service: GroupService = Depends(get_group_service)):
    result = await service.get_currencies(group_id)
    return handle_service_result(result)

@group_router.get("/{group_id}")
async def get_group(group_id: int, service: GroupService = Depends(get_group_service)):
    result = await service.get_group_by_id(group_id)
    return handle_service_result(result)