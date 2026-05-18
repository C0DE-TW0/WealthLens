"""
schemas/bank.py
───────────────
Pydantic v2 schemas for bank account and transaction endpoints.

Field names are aligned to match the ORM model (and DDL) exactly so that
`**data.model_dump()` can be passed directly to model constructors.

BUG FIXES vs original:
  • BankAccountCreate: removed non-existent `account_name` and `currency`
    columns; added required `account_number`; fixed account_type enum values
    ("fd" → "fixed_deposit", "rd" → "recurring_deposit").
  • BankAccountResponse: removed non-existent `account_name`/`currency`;
    added `account_number`, `is_active`, `updated_at`.
  • BankTransactionCreate: renamed `transaction_date` → `txn_date` (matches
    model column); removed non-existent `transaction_type`/`category`; `amount`
    is now signed (positive = credit, negative = debit, per DDL convention).
  • BankTransactionResponse: renamed `transaction_date` → `txn_date`; added
    `balance_after`; removed non-existent `transaction_type`/`category`.
"""

from datetime import date, datetime
from decimal import Decimal
from typing import Literal, Optional

from pydantic import BaseModel, Field


# ── Bank Account ──────────────────────────────────────────────────────────────

class BankAccountCreate(BaseModel):
    bank_name:      str     = Field(..., min_length=1, max_length=100)
    account_type:   Literal[
        "savings", "current", "salary", "fixed_deposit", "recurring_deposit"
    ] = "savings"
    account_number: str     = Field(..., min_length=1, max_length=20)
    balance:        Decimal = Field(default=Decimal("0.00"), ge=0)


class BankAccountResponse(BaseModel):
    id:             int
    user_id:        int
    bank_name:      str
    account_type:   str
    account_number: str
    balance:        Decimal
    is_active:      bool
    created_at:     datetime
    updated_at:     datetime

    model_config = {"from_attributes": True}


# ── Bank Transaction ──────────────────────────────────────────────────────────

class BankTransactionCreate(BaseModel):
    """
    `amount` follows the DDL convention: positive = credit, negative = debit.
    The service computes `balance_after` automatically — clients should not
    send it.
    """
    txn_date:    date            # renamed from `transaction_date`
    description: str             = Field(..., min_length=1, max_length=255)
    amount:      Decimal         # signed; positive=credit, negative=debit
    reference_no: Optional[str] = Field(None, max_length=64)


class BankTransactionResponse(BaseModel):
    id:           int
    account_id:   int
    txn_date:     date
    description:  str
    amount:       Decimal
    balance_after: Decimal
    reference_no: Optional[str]
    created_at:   datetime

    model_config = {"from_attributes": True}