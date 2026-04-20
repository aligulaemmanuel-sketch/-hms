"""
AI schemas
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List

class SymptomCheckRequest(BaseModel):
    symptoms: List[str]
    age: Optional[int] = None
    gender: Optional[str] = None
    duration: Optional[str] = None
    severity: Optional[int] = 5

class SymptomCheckResponse(BaseModel):
    possible_conditions: List[dict]
    urgency_level: int
    recommended_action: str
    disclaimer: str = "This is not a medical diagnosis. Please consult a healthcare professional."

class AIFollowupRequest(BaseModel):
    patient_id: Optional[str] = None
    patient_name: str
    doctor_name: Optional[str] = None
    appointment_summary: str
    medications: List[str] = Field(default_factory=list)
    last_visit_date: Optional[str] = None

class AIFollowupResponse(BaseModel):
    followup_plan: str
    prescription_followup: List[dict]
    recommendation: str
    ai_notes: str
    subscription_recommendation: Optional[str] = None

class ReminderRequest(BaseModel):
    patient_id: Optional[str] = None
    patient_name: Optional[str] = None
    contact_email: Optional[EmailStr] = None
    contact_phone: Optional[str] = None
    reminder_for: str
    due_date: Optional[str] = None
    provider_name: Optional[str] = None
    session_time: Optional[str] = None
    channels: List[str] = Field(default_factory=lambda: ["email", "sms"])

class ReminderResponse(BaseModel):
    patient_name: Optional[str] = None
    reminder_for: str
    sent_channels: List[str]
    messages: List[dict]
    monetization_offer: Optional[str] = None

class AlertRequest(BaseModel):
    patient_id: Optional[str] = None
    patient_name: str
    doctor_name: str
    doctor_email: Optional[EmailStr] = None
    doctor_phone: Optional[str] = None
    issue_type: str = "medication_skip"
    issue_details: str
    missed_medication: Optional[str] = None
    missed_dose_time: Optional[str] = None
    current_medications: List[str] = Field(default_factory=list)
    channels: List[str] = Field(default_factory=lambda: ["email", "sms"])

class AlertResponse(BaseModel):
    doctor_name: str
    patient_name: str
    issue_type: str
    alert_summary: str
    sent_channels: List[str]
    messages: List[dict]
    escalation_recommendation: Optional[str] = None
