"""
models/bank.py
──────────────
ORM models for `bank_accounts` and `bank_transactions` tables.

A BankAccount belongs to a User.
Each BankTransaction belongs to a BankAccount and adjusts its balance.
"""

from datetime import date
from decimal import Decimal

from sqlalchemy import (Column, Date, DateTime, Enum, ForeignKey,
                        Integer, Numeric, String)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from database import Base


class BankAccount(Base):
    __tablename__ = "bank_accounts"

    id           = Column(Integer, primary_key=True, index=True)
    user_id      = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"),
                          nullable=False, index=True)
    bank_name    = Column(String(100), nullable=False)
    account_type = Column(
        Enum("savings", "current", "salary", "fixed_deposit", "recurring_deposit", name="bank_account_type"),
        nullable=False,
        default="savings",
    )
    account_number = Column(String(20), nullable=False)
    balance      = Column(Numeric(15, 2), nullable=False, default=Decimal("0.00"))
    is_active    = Column(Integer, nullable=False, default=1)
    created_at   = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at   = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    # ── Relationships ─────────────────────────────────────────────────────────
    user         = relationship("User", back_populates="bank_accounts")
    transactions = relationship("BankTransaction", back_populates="account",
                                cascade="all, delete-orphan",
                                order_by="BankTransaction.txn_date.desc()")


class BankTransaction(Base):
    __tablename__ = "bank_transactions"

    id           = Column(Integer, primary_key=True, index=True)
    account_id   = Column(Integer, ForeignKey("bank_accounts.id", ondelete="CASCADE"),
                          nullable=False, index=True)
    txn_date     = Column(Date, nullable=False)
    description  = Column(String(255), nullable=False)
    amount       = Column(Numeric(15, 2), nullable=False)
    balance_after = Column(Numeric(15, 2), nullable=False)
    reference_no = Column(String(64), nullable=True)
    created_at   = Column(DateTime, server_default=func.now(), nullable=False)

    # ── Relationships ─────────────────────────────────────────────────────────
    account = relationship("BankAccount", back_populates="transactions")
