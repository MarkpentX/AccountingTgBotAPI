from typing import Optional
from pydantic import BaseModel

class CreateGroupRequest(BaseModel):
    name: Optional[str]
    language: Optional[str]
    group_id: int
    owner_id: int

class GetGroupChecksRequest(BaseModel):
    user_id: int
    group_id: int