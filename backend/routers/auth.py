"""
routers/auth.py
───────────────
Authentication endpoints — register and login.

These are the only public routes (no JWT required).
All other routers use `Depends(get_current_user)`.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from dependencies import get_db
from schemas.auth import LoginRequest, RegisterRequest, TokenResponse, UserResponse
from services import auth_service

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    """
    Create a new WealthLens account.

    - Validates email format and password length via Pydantic.
    - Returns the created user (without the password hash).
    - Returns **400** if the email is already registered.
    """
    try:
        user = auth_service.create_user(db, payload)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))
    return user


@router.post(
    "/login",
    response_model=TokenResponse,
    summary="Login and receive a JWT access token",
)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    """
    Authenticate with email + password.

    Returns a **Bearer** JWT token valid for `ACCESS_TOKEN_EXPIRE_MINUTES` minutes.
    Pass this token in the `Authorization: Bearer <token>` header for all
    protected endpoints.

    Returns **401** on invalid credentials.
    """
    user = auth_service.authenticate_user(db, payload.email, payload.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    token = auth_service.create_access_token(user.id)
    return TokenResponse(access_token=token)
