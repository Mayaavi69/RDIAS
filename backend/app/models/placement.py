from sqlalchemy import Column, Integer, String, ForeignKey, Text, DateTime, JSON, Boolean, Float
from sqlalchemy.dialects.postgresql import UUID, ARRAY
from sqlalchemy.orm import relationship
from app.db.base_class import Base
import uuid
from datetime import datetime

class StudentProfile(Base):
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("user.id"), unique=True, nullable=False)
    
    full_name = Column(String, index=True)
    degree = Column(String)
    specialization = Column(String)
    batch = Column(String)
    cgpa = Column(Float)
    
    skills = Column(JSON, default=list) # List of strings
    experience = Column(JSON, default=list) # List of dicts
    education = Column(JSON, default=list) # List of dicts
    certifications = Column(JSON, default=list) # List of dicts
    
    linkedin_url = Column(String)
    resume_url = Column(String)
    
    user = relationship("User", backref="profile")

class Company(Base):
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    name = Column(String, index=True, nullable=False)
    industry = Column(String)
    website = Column(String)
    tier = Column(String) # Tier 1, 2, 3
    
    jobs = relationship("Job", back_populates="company")

class Job(Base):
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    company_id = Column(UUID(as_uuid=True), ForeignKey("company.id"), nullable=False)
    
    title = Column(String, index=True, nullable=False)
    description = Column(Text)
    requirements = Column(JSON, default=list) # List of skills/reqs
    location = Column(String)
    salary_range = Column(String)
    
    posted_at = Column(DateTime, default=datetime.utcnow)
    deadline = Column(DateTime)
    is_active = Column(Boolean, default=True)
    
    company = relationship("Company", back_populates="jobs")
    applications = relationship("Application", back_populates="job")

class Application(Base):
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("user.id"), nullable=False)
    job_id = Column(UUID(as_uuid=True), ForeignKey("job.id"), nullable=False)
    
    status = Column(String, default="APPLIED") # APPLIED, SHORTLISTED, INTERVIEW, OFFERED, REJECTED
    applied_at = Column(DateTime, default=datetime.utcnow)
    
    job = relationship("Job", back_populates="applications")
    user = relationship("User", backref="applications")
