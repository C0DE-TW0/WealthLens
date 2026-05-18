"""
schemas/cashflow.py
───────────────────
Pydantic v2 schemas for cashflow recurring items, transactions, and summary.

BUG FIXES vs original:
  • RecurringItemCreate/Response: renamed `name` → `item_name`, `item_type`
    → `flow_type` to match ORM model columns.
  • CashflowTransactionCreate/Response: renamed `transaction_date` → `txn_date`,
    `transaction_type` → `flow_type` to match ORM model columns; added
    `payment_method`, `notes`, `recurring_id` which the model expects.
  • MonthlySummary: renamed `net_cashflow` → `net_savings` to match the exact
    alias in vw_monthly_cashflow (the service was querying a non-existent column
    causing a silent data mismatch / KeyError).
"""

from datetime import date, datetime
from decimal import Decimal
from typing import Literal, Optional

from pydantic import BaseModel, Field


# ── Recurring item ────────────────────────────────────────────────────────────

class RecurringItemCreate(BaseModel):
    item_name:  str     = Field(..., min_length=1, max_length=100)   # was `name`
    flow_type:  Literal["income", "expense"]                          # was `item_type`
    category:   str     = Field(..., min_length=1, max_length=50)
    amount:     Decimal = Field(..., gt=0)
    frequency:  Literal["daily", "weekly", "monthly", "quarterly", "annual"] = "monthly"
    due_day:    Optional[int] = Field(None, ge=1, le=31)
    start_date: date
    end_date:   Optional[date] = None


class RecurringItemResponse(BaseModel):
    id:         int
    item_name:  str       # was `name`
    flow_type:  str       # was `item_type`
    category:   str
    amount:     Decimal
    frequency:  str
    due_day:    Optional[int]
    is_active:  bool
    start_date: date
    end_date:   Optional[date]
    created_at: datetime

    model_config = {"from_attributes": True}


# ── Cashflow Transaction ──────────────────────────────────────────────────────

class CashflowTransactionCreate(BaseModel):
    txn_date:       date                                              # was `transaction_date`
    description:    str             = Field(..., min_length=1, max_length=255)
    flow_type:      Literal["income", "expense"]                     # was `transaction_type`
    category:       str             = Field(..., min_length=1, max_length=50)
    amount:         Decimal         = Field(..., gt=0)
    payment_method: Literal[
        "cash", "upi", "netbanking", "card", "auto_debit", "other"
    ] = "upi"
    notes:          Optional[str]   = Field(None, max_length=500)
    recurring_id:   Optional[int]   = None


class CashflowTransactionResponse(BaseModel):
    id:             int
    user_id:        int
    txn_date:       date            # was `transaction_date`
    description:    str
    flow_type:      str             # was `transaction_type`
    category:       str
    amount:         Decimal
    payment_method: str
    notes:          Optional[str]
    created_at:     datetime

    model_config = {"from_attributes": True}


# ── Monthly Summary (from vw_monthly_cashflow) ────────────────────────────────

class MonthlySummary(BaseModel):
    """
    Column names MUST match the view's SELECT aliases exactly.
    The view uses `net_savings` — the old schema had `net_cashflow` which
    caused a KeyError / validation failure at runtime.
    """
    month:         str      # e.g. "2025-05"
    total_income:  Decimal
    total_expense: Decimal
    net_savings:   Decimal  # was `net_cashflow` — fixed to match view alias

    model_config = {"from_attributes": True}