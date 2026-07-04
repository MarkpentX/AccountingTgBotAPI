from datetime import datetime

from pydantic import BaseModel

class CreateAccountReq(BaseModel):
    user_id: int
    created_at: datetime
    accounts: dict[str, float] = {}
    is_start_of_day: bool = True

class EditLastAccountReq(BaseModel):
    user_id: int
    accounts: dict[str, float] = {}

