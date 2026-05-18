"""
models/cashflow.py
──────────────────
ORM models for `cashflow_recurring_items` and `cashflow_transactions` tables.

RecurringItems represent fixed monthly income/expenses (salary, rent, SIP).
CashflowTransactions are actual logged cash movements for a given period.
"""

from sqlalchemy import (Column, Date, DateTime, Enum, ForeignKey,
                        Integer, Numeric, String)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from database import Base


class CashflowRecurringItem(Base):
    __tablename__ = "cashflow_recurring_items"

    id        = Column(Integer, primary_key=True, index=True)
    user_id   = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"),
                       nullable=False, index=True)
    item_name = Column(String(100), nullable=False)
    flow_type = Column(
        Enum("income", "expense", name="cashflow_flow_type"),
        nullable=False,
    )
    category  = Column(String(50), nullable=False)
    amount    = Column(Numeric(15, 2), nullable=False)
    frequency = Column(
        Enum("daily", "weekly", "monthly", "quarterly", "annual", name="cashflow_frequency"),
        nullable=False,
        default="monthly",
    )
    due_day   = Column(Integer, nullable=True)
    is_active = Column(Integer, nullable=False, default=1)
    start_date = Column(Date, nullable=False)
    end_date  = Column(Date, nullable=True)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)

    # ── Relationships ─────────────────────────────────────────────────────────
    user = relationship("User", back_populates="cashflow_recurring")


class CashflowTransaction(Base):
    __tablename__ = "cashflow_transactions"

    id           = Column(Integer, primary_key=True, index=True)
    user_id      = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"),
                          nullable=False, index=True)
    recurring_id = Column(Integer, ForeignKey("cashflow_recurring_items.id", ondelete="SET NULL"),
                          nullable=True)
    txn_date     = Column(Date, nullable=False)
    description  = Column(String(255), nullable=False)
    flow_type    = Column(
        Enum("income", "expense", name="cashflow_txn_flow_type"),
        nullable=False,
    )
    category     = Column(String(50), nullable=False)
    amount       = Column(Numeric(15, 2), nullable=False)
    payment_method = Column(
        Enum("cash", "upi", "netbanking", "card", "auto_debit", "other", name="payment_method"),
        nullable=False,
        default="upi",
    )
    notes        = Column(String(255), nullable=True)
    created_at   = Column(DateTime, server_default=func.now(), nullable=False)

    # ── Relationships ─────────────────────────────────────────────────────────
    user = relationship("User", back_populates="cashflow_transactions")
