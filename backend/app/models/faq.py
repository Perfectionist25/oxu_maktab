from sqlalchemy import Column, String, Text, Integer, Boolean
from .base import BaseEntity

class Faq(BaseEntity):
    __tablename__ = 'faq'

    question = Column(String(300), nullable=False)
    answer = Column(Text, nullable=False)
    category = Column(String(100))
    sort_order = Column(Integer, default=0, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)