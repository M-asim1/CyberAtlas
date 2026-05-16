from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from datetime import datetime

class OrganizationBase(BaseModel):
    name: str
    slug: str

class OrganizationResponse(OrganizationBase):
    id: UUID
    plan: str
    created_at: datetime
    
    class Config:
        from_attributes = True
