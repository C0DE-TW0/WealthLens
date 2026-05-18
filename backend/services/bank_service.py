"""
services/bank_service.py
────────────────────────
Business logic for bank accounts and transactions.

BUG FIXES vs original:
  • get_transactions: was ordering by `BankTransaction.transaction_date`
    which does not exist — fixed to `BankTransaction.txn_date`.
  • create_transaction: was doing `**data.model_dump()` which passed
    `transaction_type` and `category` (non-existent model columns) and
    missed the required `balance_after` column. Replaced with explicit
    field mapping; service now computes `balance_after` automatically.
  • create_account: **data.model_dump() now works because the schema
    field names are aligned to the model in the fixed schemas/bank.py.
"""

from typing import List

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models.bank import BankAccount, BankTransaction
from schemas.bank import BankAccountCreate, BankTransactionCreate


# ── Bank Accounts ─────────────────────────────────────────────────────────────

def get_accounts(db: Session, user_id: int) -> List[BankAccount]:
    return (
        db.query(BankAccount)
        .filter(BankAccount.user_id == user_id)
        .order_by(BankAccount.created_at.desc())
        .all()
    )


def create_account(db: Session, user_id: int, data: BankAccountCreate) -> BankAccount:
    account = BankAccount(user_id=user_id, **data.model_dump())
    db.add(account)
    db.commit()
    db.refresh(account)
    return account


def get_account_or_404(db: Session, account_id: int, user_id: int) -> BankAccount:
    """Fetch a single account — ensure it belongs to the requesting user."""
    account = (
        db.query(BankAccount)
        .filter(BankAccount.id == account_id, BankAccount.user_id == user_id)
        .first()
    )
    if not account:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Bank account not found.")
    return account


# ── Bank Transactions ─────────────────────────────────────────────────────────

def get_transactions(
    db: Session, account_id: int, user_id: int
) -> List[BankTransaction]:
    # Verify ownership before fetching child records.
    get_account_or_404(db, account_id, user_id)
    return (
        db.query(BankTransaction)
        .filter(BankTransaction.account_id == account_id)
        .order_by(BankTransaction.txn_date.desc())   # BUG FIX: was `.transaction_date`
        .all()
    )


def create_transaction(
    db: Session, account_id: int, user_id: int, data: BankTransactionCreate
) -> BankTransaction:
    """
    Log a transaction and update the account balance in one commit.

    `amount` convention (per DDL): positive = credit, negative = debit.
    `balance_after` is computed here — clients do not send it.
    """
    account = get_account_or_404(db, account_id, user_id)

    new_balance = account.balance + data.amount   # signed amount handles both directions

    # BUG FIX: old code did `**data.model_dump()` which:
    #   1. passed non-existent `transaction_type` / `category` to the ORM constructor
    #   2. omitted required `balance_after` column
    txn = BankTransaction(
        account_id=account_id,
        txn_date=data.txn_date,
        description=data.description,
        amount=data.amount,
        balance_after=new_balance,
        reference_no=data.reference_no,
    )
    db.add(txn)

    account.balance = new_balance   # keep the account balance in sync

    db.commit()
    db.refresh(txn)
    return txn