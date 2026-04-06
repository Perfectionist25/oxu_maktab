from sqlalchemy import Column, String, DateTime, func
from .base import BaseEntity

class GalleryImage(BaseEntity):
    __tablename__ = 'gallery_images'

    title = Column(String(180), nullable=False)
    image_url = Column(String(500), nullable=False)
    category = Column(String(100), nullable=False)
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())