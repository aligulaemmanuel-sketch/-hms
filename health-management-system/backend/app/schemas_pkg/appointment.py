"""
Appointment schemas
"""
import uuid
import enum
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel

from app.schemas_pkg.patient import PatientDetailResponse
from app.schemas_pkg.provider import ProviderDetailResponse

class AppointmentStatus(str, enum.Enum):
    SCHEDULED = "scheduled"
    CONFIRMED = "confirmed"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    NO_SHOW = "no_show"

class AppointmentBase(BaseModel):
    patient_id: uuid.UUID
    provider_id: uuid.UUID
    scheduled_date: datetime
    duration_minutes: int = 30
    type: str = "consultation"
    chief_complaint: Optional[str] = None
    symptoms: Optional[List[str]] = []

class AppointmentCreate(AppointmentBase):
    pass

class AppointmentUpdate(BaseModel):
    status: Optional[AppointmentStatus] = None
    diagnosis: Optional[str] = None
    notes: Optional[str] = None
    prescription: Optional[List[dict]] = None

class AppointmentResponse(AppointmentBase):
    id: uuid.UUID
    status: AppointmentStatus
    ai_triage_urgency: Optional[int] = None
    ai_triage_notes: Optional[str] = None
    diagnosis: Optional[str] = None
    notes: Optional[str] = None
    prescription: Optional[List[dict]] = None
    created_at: datetime

    class Config:
        from_attributes = True

class AppointmentDetailResponse(AppointmentResponse):
    patient: PatientDetailResponse
    provider: ProviderDetailResponse

    class Config:
        from_attributes = True
