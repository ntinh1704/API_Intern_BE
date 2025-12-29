from pydantic import BaseModel
from typing import Optional
from .general import ListGeneral, ID_NAME


class UserBase(BaseModel):
    id: Optional[int]
    username: Optional[str]
    # email: str="admin@gmail.com"
    password: Optional[str]


class UserCreate(UserBase):
    pass


class UserResponse(UserBase):
    id: int


class LoginRequest(BaseModel):
    username: str = "admin"
    password: str = "admin"


class LoginResponse(BaseModel):
    access_token: str
    refresh_token: str
    # token_type: str = "bearer"


class UserUpdate(BaseModel):
    username: Optional[str]
    password: Optional[str]
