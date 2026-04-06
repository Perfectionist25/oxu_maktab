from sqlalchemy import Column, String, Text, Boolean, DateTime
from .base import BaseEntity

class News(BaseEntity):
    __tablename__ = 'news'

    title = Column(String(200), nullable=False)
    slug = Column(String(220), unique=True, nullable=False)
    summary = Column(String(500), nullable=False)
    content = Column(Text, nullable=False)
    featured_image = Column(String(500))
    category = Column(String(100))
    is_published = Column(Boolean, default=False, nullable=False)
    published_at = Column(DateTime(timezone=True))