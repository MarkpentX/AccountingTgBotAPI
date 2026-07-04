from typing import Dict
from pydantic import BaseModel, ConfigDict


class AccountResponse(BaseModel):
    id: int
    accounts: Dict[str, float]
    is_start_of_day: bool

    model_config = ConfigDict(from_attributes=True)