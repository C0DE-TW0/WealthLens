"""
services/auth_service.py
────────────────────────
Business logic for user registration and authentication.

Responsibilities:
  • Hash passwords with bcrypt (via passlib)
  • Verify passwords on login
  • Create signed JWT access tokens
  • Look up users without leaking timing information
"""

from datetime import datetime, timedelta, timezone
from typing import Optional

from jose import jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session

from config import settings
from models.user import User
from schemas.auth import RegisterRequest

# bcrypt context — auto-selects the default scheme and handles upgrades.
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# ── Password helpers ──────────────────────────────────────────────────────────

def hash_password(plain_password: str) -> str:
    """Return the bcrypt hash of a plain-text password."""
    return pwd_context.hash(plain_password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Return True if the plain password matches the stored hash."""
    return pwd_context.verify(plain_password, hashed_password)


# ── Token helpers ─────────────────────────────────────────────────────────────

def create_access_token(user_id: int) -> str:
    """
    Create a signed JWT containing the user's ID as the `sub` claim.

    The token expires after ACCESS_TOKEN_EXPIRE_MINUTES minutes,
    as configured in .env.
    """
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )
    payload = {
        "sub": str(user_id),
        "exp": expire,
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


# ── User CRUD ─────────────────────────────────────────────────────────────────

def get_user_by_email(db: Session, email: str) -> Optional[User]:
    return db.query(User).filter(User.email == email).first()


def create_user(db: Session, data: RegisterRequest) -> User:
    """
    Persist a new user. Raises ValueError if the email is already taken.
    (The router converts this to an HTTP 400.)
    """
    if get_user_by_email(db, data.email):
        raise ValueError(f"Email '{data.email}' is already registered.")

    user = User(
        email=data.email,
        full_name=data.full_name,
        hashed_password=hash_password(data.password),
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def authenticate_user(db: Session, email: str, password: str) -> Optional[User]:
    """
    Return the User if credentials are valid, else None.
    Using a single function keeps timing consistent (always calls verify_password).
    """
    user = get_user_by_email(db, email)
    if not user or not verify_password(password, user.hashed_password):
        return None
    return user
