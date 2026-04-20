"""
Document Model (Prescriptions, Lab Reports, etc.)
"""
import uuid
import enum
from sqlalchemy import Column, String, DateTime, Text, ForeignKey, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base

class DocumentType(str, enum.Enum):
    PRESCRIPTION = "prescription"
    LAB_REPORT = "lab_report"
    IMAGING = "imaging"
    DISCHARGE_SUMMARY = "discharge_summary"
    REFERRAL = "referral"
    MEDICAL_CERTIFICATE = "medical_certificate"
    OTHER = "other"

class Document(Base):
    __tablename__ = "documents"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    patient_id = Column(UUID(as_uuid=True), ForeignKey("patients.id"), nullable=False)
    provider_id = Column(UUID(as_uuid=True), ForeignKey("providers.id"))
    appointment_id = Column(UUID(as_uuid=True), ForeignKey("appointments.id"))
    
    # Document Info
    type = Column(SQLEnum(DocumentType), nullable=False)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    file_url = Column(String(500))
    file_type = Column(String(50))
    
    # FHIR Compliance
    fhir_resource_id = Column(String(50))
    fhir_metadata = Column(JSON, default=dict)
    
    # Content (for prescriptions, etc.)
    content = Column(JSON, default=dict)
    
    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    
    # Relationships
    patient = relationship("Patient", back_populates="documents")
    provider = relationship("Provider", back_populates="documents")
    appointment = relationship("Appointment")
