"""
schemas/debt.py
───────────────
Pydantic v2 schemas for debt and payment endpoints.

BUG FIXES vs original:
  • DebtCreate/Response: renamed `name` → `debt_name` to match ORM model;
    replaced non-existent `status` field with `is_closed: bool` (the model
    uses a boolean column, not a string status enum).
  • DebtPaymentCreate/Response: renamed `principal_paid` → `principal_portion`
    and `interest_paid` → `interest_portion` to match ORM model columns;
    added required `balance_after` (NOT NULL in DDL).
  • DebtCreate: removed `"student_loan"` from debt_type enum — not in DDL;
    added `"education_loan"` which is in the DDL.
"""

from datetime import date, datetime
from decimal import Decimal
from typing import Literal, Optional

from pydantic import BaseModel, Field


# ── Debt ──────────────────────────────────────────────────────────────────────

class DebtCreate(BaseModel):
    debt_name:           str     = Field(..., min_length=1, max_length=100)  # was `name`
    debt_type:           Literal[
        "home_loan", "car_loan", "personal_loan",
        "education_loan",   # was "student_loan" — not in DDL
        "credit_card", "other"
    ]
    lender:              str     = Field(..., min_length=1, max_length=100)
    principal_amount:    Decimal = Field(..., gt=0)
    outstanding_balance: Decimal = Field(..., ge=0)
    interest_rate:       Decimal = Field(..., ge=0, le=100)
    emi_amount:          Optional[Decimal] = Field(None, gt=0)
    emi_day:             Optional[int]     = Field(None, ge=1, le=31)
    start_date:          date
    end_date:            Optional[date]    = None


class DebtResponse(BaseModel):
    id:                  int
    debt_name:           str       # was `name`
    debt_type:           str
    lender:              str
    principal_amount:    Decimal
    outstanding_balance: Decimal
    interest_rate:       Decimal
    emi_amount:          Optional[Decimal]
    emi_day:             Optional[int]
    start_date:          date
    end_date:            Optional[date]
    is_closed:           bool      # was `status: str` — model uses boolean
    created_at:          datetime
    updated_at:          datetime

    model_config = {"from_attributes": True}


# ── Debt Payment ──────────────────────────────────────────────────────────────

class DebtPaymentCreate(BaseModel):
    payment_date:       date
    amount_paid:        Decimal = Field(..., gt=0)
    principal_portion:  Decimal = Field(default=Decimal("0.00"), ge=0)  # was `principal_paid`
    interest_portion:   Decimal = Field(default=Decimal("0.00"), ge=0)  # was `interest_paid`
    balance_after:      Decimal = Field(..., ge=0)   # required by model; client sends it
    notes:              Optional[str] = Field(None, max_length=255)


class DebtPaymentResponse(BaseModel):
    id:                int
    debt_id:           int
    payment_date:      date
    amount_paid:       Decimal
    principal_portion: Decimal   # was `principal_paid`
    interest_portion:  Decimal   # was `interest_paid`
    balance_after:     Decimal
    notes:             Optional[str]
    created_at:        datetime

    model_config = {"from_attributes": True}