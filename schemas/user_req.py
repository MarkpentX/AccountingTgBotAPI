from datetime import datetime
from pydantic import BaseModel

class CreateUserRequest(BaseModel):
    telegram_id: int
    sub_end: datetime
    language: str

class EditeUserLanguageRequest(BaseModel):
    telegram_id: int
    language: str

class RenewSubscriptionRequest(BaseModel):
    telegram_id: int
    sub_end: datetime

class AddSlotRequest(BaseModel):
    telegram_id: int
    slot_count: int
    
class AddAccountRequest(BaseModel):
    telegram_id: int
    key: str
    value: float