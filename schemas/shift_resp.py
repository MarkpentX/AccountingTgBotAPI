from pydantic import BaseModel

class ShiftResponse(BaseModel):
    id: int
    group_id: int

    class Config:
        from_attributes = True