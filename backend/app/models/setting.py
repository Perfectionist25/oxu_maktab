from sqlalchemy import Column, String, Text
from .base import BaseEntity

class Setting(BaseEntity):
    __tablename__ = 'settings'

    setting_key = Column(String(150), unique=True, nullable=False)
    setting_value = Column(Text, nullable=False)