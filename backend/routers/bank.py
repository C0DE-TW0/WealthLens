"""
routers/bank.py
───────────────
Bank account and transaction endpoints.

All routes are scoped to the authenticated user — a user can only
read/write their own accounts and transactions.
"""

from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from dependencies import get_current_user, get_db
from models.user import User
from schemas.bank import (BankAccountCreate, BankAccountResponse,
                           BankTransactionCreate, BankTransactionResponse)
from services import bank_service

router = APIRouter(prefix="/bank", tags=["Bank"])


# ── Accounts ──────────────────────────────────────────────────────────────────

@router.get(
    "/accounts",
    response_model=List[BankAccountResponse],
    summary="List all bank accounts with current balances",
)
def list_accounts(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return bank_service.get_accounts(db, current_user.id)


@router.post(
    "/accounts",
    response_model=BankAccountResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Add a new bank account",
)
def add_account(
    payload: BankAccountCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return bank_service.create_account(db, current_user.id, payload)


# ── Transactions ──────────────────────────────────────────────────────────────

@router.get(
    "/accounts/{account_id}/transactions",
    response_model=List[BankTransactionResponse],
    summary="Mini statement — all transactions for an account",
)
def list_transactions(
    account_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Returns transactions in reverse chronological order. Returns **404** if
    the account does not exist or does not belong to the current user."""
    return bank_service.get_transactions(db, account_id, current_user.id)


@router.post(
    "/accounts/{account_id}/transactions",
    response_model=BankTransactionResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Log a bank transaction and update account balance",
)
def add_transaction(
    account_id: int,
    payload: BankTransactionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Log a credit or debit transaction.  The parent account's balance is
    updated atomically in the same database transaction.

    Returns **404** if the account is not found.
    """
    return bank_service.create_transaction(db, account_id, current_user.id, payload)
