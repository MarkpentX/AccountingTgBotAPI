from datetime import datetime
from pydantic import BaseModel
from typing import Optional

class CreateTransactionRequest(BaseModel):
    user_id: int

    created_at: datetime

    amount_in_currency: Optional[float] = None
    currency_name: Optional[str] = None

    is_issued: bool
    is_minus: bool
    group_id: int

class DeleteGroupTransRequest(BaseModel):
    user_id: int
    group_id: int

class DeleteTransactionRequest(BaseModel):
    user_id: int

    group_id: int
    transaction_id: int
