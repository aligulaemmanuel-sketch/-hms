"""
Patient Model
"""
import uuid
from sqlalchemy import Column, String, Integer, Date, DateTime, Text, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base

class Patient(Base):
    __tablename__ = "patients"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), unique=True)
    
    # Personal Info
    date_of_birth = Column(Date)
    gender = Column(String(20))
    blood_group = Column(String(5))
    address = Column(Text)
    emergency_contact = Column(JSON)  # {name, phone, relationship}
    
    # Medical Info
    allergies = Column(JSON, default=list)
    chronic_conditions = Column(JSON, default=list)
    current_medications = Column(JSON, default=list)
    medical_history = Column(Text)
    
    # FHIR Compliance
    fhir_resource_id = Column(String(50), unique=True)
    
    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="patient_profile")
    appointments = relationship("Appointment", back_populates="patient")
    documents = relationship("Document", back_populates="patient")
