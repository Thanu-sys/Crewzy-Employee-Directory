from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Optional

class EmployeeCreate(BaseModel):
    name: str
    email: EmailStr
    role: str
    date_joined: date
    password: str

class EmployeeOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str
    date_joined: date
    user_role: Optional[str] = "User"  # Default role is User

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class LoginRequest(BaseModel):
    username: str
    password: str

class UserRole(BaseModel):
    user_role: str  # "Admin", "Manager", or "User"
