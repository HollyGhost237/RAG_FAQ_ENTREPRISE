from typing import Optional

from pydantic import BaseModel, EmailStr


class UserResponse(BaseModel):

    id: int

    first_name: str

    last_name: str

    email: EmailStr

    role: str

    is_active: bool = True

    class Config:
        from_attributes = True


class UserCreate(BaseModel):

    first_name: str

    last_name: str

    email: EmailStr

    password: str

    role: str

    is_active: bool = True


class UserUpdate(BaseModel):

    first_name: Optional[str] = None

    last_name: Optional[str] = None

    email: Optional[EmailStr] = None

    password: Optional[str] = None

    role: Optional[str] = None

    is_active: Optional[bool] = None
