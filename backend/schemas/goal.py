"""
schemas/goal.py
───────────────
Pydantic v2 schemas for financial goal endpoints.

BUG FIXES vs original:
  • GoalCreate/Response: renamed `name` → `goal_name`, `description` → `notes`
    to match ORM model columns.
  • GoalResponse: replaced non-existent `status: str` with `is_achieved: bool`
    (the model uses a boolean, not a string status enum).
  • GoalContributionCreate/Response: renamed `contribution_date` →
    `contributed_on` to match ORM model column.
  • NetWorthResponse: unchanged — view aliases already match.
"""

from datetime import date, datetime
from decimal import Decimal
from typing import Literal, Optional

from pydantic import BaseModel, Field


# ── Goal ──────────────────────────────────────────────────────────────────────

class GoalCreate(BaseModel):
    goal_name:     str     = Field(..., min_length=1, max_length=100)   # was `name`
    goal_type:     Literal[
        "emergency_fund", "vacation", "down_payment",
        "education", "retirement", "gadget", "other"
    ] = "other"
    target_amount: Decimal = Field(..., gt=0)
    current_amount: Decimal = Field(default=Decimal("0.00"), ge=0)
    target_date:   Optional[date] = None
    icon:          Optional[str]  = Field(None, max_length=50)
    notes:         Optional[str]  = None   # was `description`


class GoalResponse(BaseModel):
    id:             int
    goal_name:      str       # was `name`
    goal_type:      str
    target_amount:  Decimal
    current_amount: Decimal
    target_date:    Optional[date]
    is_achieved:    bool      # was `status: str`
    icon:           Optional[str]
    notes:          Optional[str]   # was `description`
    progress_pct:   Decimal         # injected by goal_service._attach_progress
    created_at:     datetime
    updated_at:     datetime

    model_config = {"from_attributes": True}


# ── Goal Contribution ─────────────────────────────────────────────────────────

class GoalContributionCreate(BaseModel):
    contributed_on: date              # was `contribution_date`
    amount:         Decimal = Field(..., gt=0)
    notes:          Optional[str] = Field(None, max_length=255)


class GoalContributionResponse(BaseModel):
    id:             int
    goal_id:        int
    contributed_on: date   # was `contribution_date`
    amount:         Decimal
    notes:          Optional[str]
    created_at:     datetime

    model_config = {"from_attributes": True}


# ── Net Worth (from vw_net_worth view) ────────────────────────────────────────

class NetWorthResponse(BaseModel):
    """Mirrors the columns exposed by vw_net_worth."""
    total_bank_balance:      Decimal
    total_investment_value:  Decimal
    total_goal_savings:      Decimal
    total_outstanding_debt:  Decimal
    net_worth:               Decimal

    model_config = {"from_attributes": True}