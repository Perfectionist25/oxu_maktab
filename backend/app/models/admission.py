from sqlalchemy import Column, String, Text, Date, DateTime, func
from .base import BaseEntity

class Admission(BaseEntity):
    __tablename__ = 'admissions'

    student_first_name = Column(String(120), nullable=False)
    student_last_name = Column(String(120), nullable=False)
    date_of_birth = Column(Date, nullable=False)
    grade_applying_for = Column(String(80), nullable=False)
    parent_full_name = Column(String(160), nullable=False)
    parent_phone = Column(String(60), nullable=False)
    parent_email = Column(String(160), nullable=False)
    address = Column(String(255), nullable=False)
    previous_school = Column(String(180))
    notes = Column(Text)
    submitted_at = Column(DateTime(timezone=True), server_default=func.now())