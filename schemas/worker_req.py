from pydantic import BaseModel

class AddWorkerRequest(BaseModel):
    telegram_id: int
    is_admin: bool
    owner_id: int

class DeleteWorkerRequest(BaseModel):
    telegram_id: int
    owner_id: int

class EditeWorkerLanguageRequest(BaseModel):
    telegram_id: int
    language: str
