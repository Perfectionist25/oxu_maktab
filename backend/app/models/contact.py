from sqlalchemy import Column, String, Text, DateTime, func
from .base import BaseEntity

class ContactMessage(BaseEntity):
    __tablename__ = 'contact_messages'

    full_name = Column(String(160), nullable=False)
    phone = Column(String(60), nullable=False)
    email = Column(String(160), nullable=False)
    subject = Column(String(180), nullable=False)
    message = Column(Text, nullable=False)
    submitted_at = Column(DateTime(timezone=True), server_default=func.now())