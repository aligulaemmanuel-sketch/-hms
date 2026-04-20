"""
Provider schemas
"""
import uuid
from datetime import datetime
from decimal import Decimal
from typing import Optional, List
from pydantic import BaseModel

from app.schemas_pkg.user import UserResponse

class ProviderBase(BaseModel):
    specialization: str
    department: Optional[str] = None
    license_number: Optional[str] = None
    years_experience: Optional[int] = None
    education: Optional[List[dict]] = []
    availability_schedule: Optional[dict] = {}
    max_patients_per_day: int = 20
    consultation_fee: Optional[Decimal] = None
    bio: Optional[str] = None

class ProviderCreate(ProviderBase):
    pass

class ProviderResponse(ProviderBase):
    id: uuid.UUID
    user_id: uuid.UUID
    rating: Decimal
    total_reviews: int
    created_at: datetime

    class Config:
        from_attributes = True

class ProviderDetailResponse(ProviderResponse):
    user: UserResponse

    class Config:
        from_attributes = True
