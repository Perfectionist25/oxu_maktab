from sqlalchemy import Column, String, Text, Boolean, Date, Time
from .base import BaseEntity

class Event(BaseEntity):
    __tablename__ = 'events'

    title = Column(String(200), nullable=False)
    slug = Column(String(220), unique=True, nullable=False)
    summary = Column(String(500), nullable=False)
    description = Column(Text, nullable=False)
    featured_image = Column(String(500))
    category = Column(String(100))
    event_date = Column(Date, nullable=False)
    start_time = Column(Time)
    end_time = Column(Time)
    location = Column(String(200))
    is_published = Column(Boolean, default=False, nullable=False)