"""
Dashboard schemas
"""
from pydantic import BaseModel
from typing import List

from app.schemas_pkg.appointment import AppointmentResponse

class DashboardStats(BaseModel):
    total_patients: int
    total_appointments_today: int
    pending_appointments: int
    completed_appointments: int
    recent_appointments: List[AppointmentResponse]
    upcoming_appointments: List[AppointmentResponse]
