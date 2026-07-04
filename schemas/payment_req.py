from enum import Enum
from typing import Optional

from pydantic import BaseModel


class RefType(str, Enum):
    # (3 бук)7цирф(команда) -> напр. ABC1234567TEAM
    PREFIX_NUM_TEAM = "Prefix+Num+Team"
    # (3 бук)(команда)7цифр -> напр. ABCTEAM1234567
    PREFIX_TEAM_NUM = "Prefix+Team+Num"
    # inv-(4цифр)(команда)(3цифри) -> напр. inv-1243team123
    INV_NUM_TEAM_NUM = "Inv+Num+Team+Num"
    # inv-(4цифр)(команда)(3цифри)(3 букви) -> напр. inv-1243team123abc
    INV_LONG = "Inv+Long"
    # Inv-(3 букви)7цифр(команда) -> напр. Inv-ABC1234567TEAM
    INV_PREFIX_NUM_TEAM = "Inv+Prefix+Num+Team"
    # Inv-7цифр(команда) -> напр. Inv-1234567TEAM
    INV_NUM_TEAM = "Inv+Num+Team"
    # Inv-(дата)(номер) -> напр. Inv-30062026-01
    INV_DATE = "Inv+Date"
    PRIVATE_TRANSFER = "Private+Transfer"

class CreatePaymentDetailsReq(BaseModel):
    user_id: int
    recipient: Optional[str] = None
    iban: Optional[str] = None
    bic: Optional[str] = None
    address: Optional[str] = None
    bank: Optional[str] = None
    bank_address: Optional[str] = None
    type_of_ref: RefType

class DeletePaymentDetailsReq(BaseModel):
    payment_id: int
    user_id: int

class GetCountriesReq(BaseModel):
    user_id: int

class GetPaymentDetailsByCountryReq(BaseModel):
    user_id: int
    country_code: str

class GetAccountReq(BaseModel):
    payment_id: int
    user_id: int
    group_id: int