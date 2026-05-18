"""
schemas/auth.py
───────────────
Pydantic v2 schemas for authentication endpoints.

Separating request from response schemas keeps the API surface explicit —
we never accidentally leak hashed_password in a response.
"""

from pydantic import BaseModel, EmailStr, Field


# ── Request schemas ───────────────────────────────────────────────────────────

class RegisterRequest(BaseModel):
    email:     EmailStr
    full_name: str      = Field(..., min_length=2, max_length=255)
    password:  str      = Field(..., min_length=8,
                                description="At least 8 characters")


class LoginRequest(BaseModel):
    email:    EmailStr
    password: str


# ── Response schemas ──────────────────────────────────────────────────────────

class TokenResponse(BaseModel):
    access_token: str
    token_type:   str = "bearer"


class UserResponse(BaseModel):
    id:        int
    email:     str
    full_name: str

    model_config = {"from_attributes": True}   # enables ORM-mode in Pydantic v2
