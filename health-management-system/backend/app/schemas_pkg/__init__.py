"""
Schema package exports
"""
from app.schemas_pkg.user import (
    UserRole,
    UserBase,
    UserCreate,
    UserResponse,
)
from app.schemas_pkg.patient import (
    PatientBase,
    PatientCreate,
    PatientResponse,
    PatientDetailResponse,
)
from app.schemas_pkg.provider import (
    ProviderBase,
    ProviderCreate,
    ProviderResponse,
    ProviderDetailResponse,
)
from app.schemas_pkg.appointment import (
    AppointmentStatus,
    AppointmentBase,
    AppointmentCreate,
    AppointmentUpdate,
    AppointmentResponse,
    AppointmentDetailResponse,
)
from app.schemas_pkg.ai import (
    SymptomCheckRequest,
    SymptomCheckResponse,
    AIFollowupRequest,
    AIFollowupResponse,
    ReminderRequest,
    ReminderResponse,
    AlertRequest,
    AlertResponse,
)
from app.schemas_pkg.auth import Token, LoginRequest
from app.schemas_pkg.dashboard import DashboardStats

__all__ = [
    "UserRole",
    "UserBase",
    "UserCreate",
    "UserResponse",
    "PatientBase",
    "PatientCreate",
    "PatientResponse",
    "PatientDetailResponse",
    "ProviderBase",
    "ProviderCreate",
    "ProviderResponse",
    "ProviderDetailResponse",
    "AppointmentStatus",
    "AppointmentBase",
    "AppointmentCreate",
    "AppointmentUpdate",
    "AppointmentResponse",
    "AppointmentDetailResponse",
    "SymptomCheckRequest",
    "SymptomCheckResponse",
    "AIFollowupRequest",
    "AIFollowupResponse",
    "ReminderRequest",
    "ReminderResponse",
    "AlertRequest",
    "AlertResponse",
    "Token",
    "LoginRequest",
    "DashboardStats",
]
