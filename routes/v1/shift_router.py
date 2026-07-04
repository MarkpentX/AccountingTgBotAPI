from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from repository import GroupRepository, ShiftRepository, UserRepository
from schemas import CreateShiftRequest, ShiftResponse, GetShiftsRequest
from services import ShiftService, GroupService, UserService

shift_router = APIRouter()

async def get_shift_service(session: AsyncSession = Depends(get_db)) -> ShiftService:
    return ShiftService(ShiftRepository(session), GroupService(GroupRepository(session), UserService(UserRepository(session))))

def handle_service_result(result):
    if result.is_success:
        return result.data
    # status_code = USER_ERROR_STATUS_MAP.get(result.error, status.HTTP_500_INTERNAL_SERVER_ERROR)
    raise HTTPException(status_code=500, detail=result.error)

@shift_router.post('/')
async def create_shift(req: CreateShiftRequest, service: ShiftService = Depends(get_shift_service)):
    result = await service.create_shift(req.user_id, req.group_id)
    return ShiftResponse.model_validate(result.data)

@shift_router.post("/get")
async def get_last_shifts(req: GetShiftsRequest, service: ShiftService = Depends(get_shift_service)):
    result = await service.get_last_shifts(req.user_id, req.group_id, req.limit)
    return handle_service_result(result)