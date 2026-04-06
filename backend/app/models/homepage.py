from sqlalchemy import Column, String, Text, Boolean
from .base import BaseEntity

class HomepageSection(BaseEntity):
    __tablename__ = 'homepage_sections'

    section_key = Column(String(120), unique=True, nullable=False)
    title_uz = Column(String(200), nullable=False)
    title_en = Column(String(200), nullable=False)
    title_ru = Column(String(200), nullable=False)
    content_uz = Column(Text, nullable=False)
    content_en = Column(Text, nullable=False)
    content_ru = Column(Text, nullable=False)
    image_url = Column(String(500))
    is_active = Column(Boolean, default=True, nullable=False)