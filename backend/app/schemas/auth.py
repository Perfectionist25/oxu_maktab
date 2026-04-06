from pydantic import BaseModel, EmailStr
from typing import List

class LoginRequest(BaseModel):
    username: str
    password: str

class RoleResponse(BaseModel):
    id: int
    name: str

class UserMeResponse(BaseModel):
    id: int
    full_name: str
    username: str
    email: EmailStr
    roles: List[RoleResponse]

class AuthResponse(BaseModel):
    token: str
    user: UserMeResponse