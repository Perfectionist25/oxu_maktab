from sqlalchemy import Column, String, Text
from .base import BaseEntity

class Teacher(BaseEntity):
    __tablename__ = 'teachers'

    full_name = Column(String(160), nullable=False)
    role = Column(String(120), nullable=False)
    bio = Column(Text, nullable=False)
    photo_url = Column(String(500))
    email = Column(String(160))
    phone = Column(String(60))