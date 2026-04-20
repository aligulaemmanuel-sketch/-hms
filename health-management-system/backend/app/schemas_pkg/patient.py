"""
Patient schemas
"""
import uuid
from datetime import date, datetime
from typing import Optional, List
from pydantic import BaseModel

from app.schemas_pkg.user import UserResponse

class PatientBase(BaseModel):
    date_of_birth: Optional[date] = None
    gender: Optional[str] = None
    blood_group: Optional[str] = None
    address: Optional[str] = None
    emergency_contact: Optional[dict] = None
    allergies: Optional[List[str]] = []
    chronic_conditions: Optional[List[str]] = []
    current_medications: Optional[List[str]] = []
    medical_history: Optional[str] = None

class PatientCreate(PatientBase):
    pass

class PatientResponse(PatientBase):
    id: uuid.UUID
    user_id: uuid.UUID
    fhir_resource_id: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True

class PatientDetailResponse(PatientResponse):
    user: UserResponse

    class Config:
        from_attributes = True
