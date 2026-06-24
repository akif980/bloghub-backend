# app/schemas.py
from pydantic import BaseModel
from datetime import datetime

class ShareCreate(BaseModel):
    post_id: int

class ShareResponse(BaseModel):
    id: int
    post_id: int
    user_id: int
    shared_at: datetime
    share_link: str
    