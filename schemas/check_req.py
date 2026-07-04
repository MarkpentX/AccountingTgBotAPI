from datetime import datetime
from enum import Enum
from pydantic import BaseModel, ConfigDict

class CheckType(str, Enum):
    GIVEN = "Сьогодні до виплати"
    PENDING = "Очікують"
    REVIEW = "На перевірці"
    CONCLUSION = "На выводе"
    BLOCKED = "Заблоковні"

class DeleteChecksReq(BaseModel):
    user_id: int
    group_id: int

class CreateCheckReq(BaseModel):
    user_id: int
    created_at: datetime
    group_id: int
    name: str
    amount: float
    currency: str
    data: str
    ref: str
    recipient: str
    iban: str
    type: CheckType

class EditCheckTypeReq(BaseModel):
    user_id: int
    group_id: int
    check_id: int
    type: CheckType

class EditCheckRefReq(BaseModel):
    user_id: int
    check_id: int
    ref: str

class EditCheckTypeByIdReq(BaseModel):
    user_id: int
    check_id: int
    type: CheckType

class CheckResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    group_id: int
    name: str
    amount: float
    currency: str
    data: str
    ref: str
    recipient: str
    iban: str
    type: str

class DeleteCheckReq(BaseModel):
    user_id: int
    group_id: int
    check_id: int

class DeleteCheckByIdReq(BaseModel):
    user_id: int
    check_id: int