from pydantic import BaseModel, EmailStr
from typing import List, Optional

from app.modules.users.schemas.role_base_schema import RoleResponse


class UserBase(BaseModel):
    email: EmailStr
    username: str
    full_name: str


class UserCreate(UserBase):
    password: str


class UserResponse(UserBase):
    id: int
    is_active: bool
    roles: List[RoleResponse] = []
    model_config = {
        "from_attributes": True
    }


class UserLogin(BaseModel):
    email: EmailStr
    password: str
