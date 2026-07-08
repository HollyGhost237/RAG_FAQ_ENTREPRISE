from pydantic import BaseModel, EmailStr

from app.api.schemas.user import UserResponse


class LoginRequest(BaseModel):

    email: EmailStr

    password: str


class LoginResponse(BaseModel):

    access_token: str

    token_type: str

    user: UserResponse