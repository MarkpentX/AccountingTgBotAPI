from pydantic import BaseModel

class CreateShiftRequest(BaseModel):
    user_id: int
    group_id: int

class GetShiftsRequest(BaseModel):
    user_id: int
    group_id: int
    limit: int