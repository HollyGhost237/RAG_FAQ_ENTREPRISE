from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from app.api.auth.dependencies import get_current_user
from app.api.models.user import User

from sqlalchemy.orm import Session

from app.api.database import get_db

from app.api.schemas.auth import (
    LoginRequest,
    LoginResponse,
)

from app.api.auth.auth_service import AuthService

router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"],
)

service = AuthService()


@router.post(
    "/login",
    response_model=LoginResponse,
)
def login(
    body: LoginRequest,
    db: Session = Depends(get_db),
):

    result = service.login(
        db,
        body.email,
        body.password,
    )

    if result is None:
        raise HTTPException(
            status_code=401,
            detail="Email ou mot de passe incorrect."
        )

    return result

@router.get("/me")
def me(
    current_user: User = Depends(get_current_user),
):

    return {
        "id": current_user.id,
        "first_name": current_user.first_name,
        "last_name": current_user.last_name,
        "email": current_user.email,
        "role": current_user.role.name,
        "is_active": current_user.is_active,
    }
