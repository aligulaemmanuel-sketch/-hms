"""
Provider (Doctor) Model
"""
import uuid
from sqlalchemy import Column, String, Integer, DateTime, Text, JSON, ForeignKey, Numeric
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base

class Provider(Base):
    __tablename__ = "providers"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), unique=True)
    
    # Professional Info
    license_number = Column(String(50), unique=True)
    specialization = Column(String(100), nullable=False)
    department = Column(String(100))
    years_experience = Column(Integer)
    education = Column(JSON, default=list)
    
    # Availability
    availability_schedule = Column(JSON, default=dict)
    max_patients_per_day = Column(Integer, default=20)
    consultation_fee = Column(Numeric(10, 2))
    
    # Ratings
    rating = Column(Numeric(2, 1), default=5.0)
    total_reviews = Column(Integer, default=0)
    
    # Metadata
    bio = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User", back_populates="provider_profile")
    appointments = relationship("Appointment", back_populates="provider")
    documents = relationship("Document", back_populates="provider")
