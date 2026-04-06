from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Table
from sqlalchemy.orm import relationship
from .base import BaseEntity

user_roles = Table(
    'user_roles',
    BaseEntity.metadata,
    Column('user_id', Integer, ForeignKey('users.id'), primary_key=True),
    Column('role_id', Integer, ForeignKey('roles.id'), primary_key=True)
)

UserRole = user_roles

class Role(BaseEntity):
    __tablename__ = 'roles'

    name = Column(String(64), unique=True, nullable=False)

class User(BaseEntity):
    __tablename__ = 'users'

    full_name = Column(String(150), nullable=False)
    username = Column(String(100), unique=True, nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    enabled = Column(Boolean, default=True, nullable=False)

    roles = relationship('Role', secondary=user_roles, backref='users')