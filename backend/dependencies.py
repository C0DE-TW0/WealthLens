"""
dependencies.py
───────────────
FastAPI dependency functions shared across all routers.

  • get_db      — yields a database session and ensures it is closed.
  • get_current_user — validates the JWT and returns the authenticated user.

Inject these via FastAPI's `Depends()` mechanism:

    @router.get("/protected")
    def my_route(db: Session = Depends(get_db),
                 current_user: User = Depends(get_current_user)):
        ...
"""

from typing import Generator

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlalchemy.orm import Session

from config import settings
from database import SessionLocal
from models.user import User

# OAuth2PasswordBearer tells FastAPI where to expect the Bearer token.
# `tokenUrl` is the login endpoint that issues the token.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


# ── Database session ──────────────────────────────────────────────────────────

def get_db() -> Generator[Session, None, None]:
    """
    Yield a SQLAlchemy session and guarantee it is closed after the request,
    even if an exception is raised mid-route.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ── Current user ──────────────────────────────────────────────────────────────

def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
) -> User:
    """
    Decode the JWT, look up the user in the database, and return it.

    Raises HTTP 401 if the token is missing, expired, or tampered with.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM],
        )
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    user = db.query(User).filter(User.id == int(user_id)).first()
    if user is None:
        raise credentials_exception

    return user
