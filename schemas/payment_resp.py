from typing import Optional
from pydantic import BaseModel
from schemas import RefType


class GetChequeReq(BaseModel):
    user_id: int
    group_id: int

class ChequeResponse(BaseModel):
    payment_id: int
    recipient: str
    iban: str
    bic: str
    address: Optional[str] = None
    bank: Optional[str] = None
    bank_address: Optional[str] = None
    type_of_ref: RefType
    ref: str
    group_name: str