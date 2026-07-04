from typing import Optional
from pydantic import BaseModel

class CreateCurrencyRequest(BaseModel):
    user_id: int

    name: str
    group_id: int
    commission: float
    to_usdt: Optional[float] = None

class DeleteCurrencyRequest(BaseModel):
    user_id: int

    group_id: int
    currency_id: int