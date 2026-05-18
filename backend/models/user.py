"""
models/user.py
──────────────
ORM model for the `users` table.

Stores authentication credentials and basic profile information.
Passwords are stored as bcrypt hashes — never in plain text.
"""

from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from database import Base


class User(Base):
    __tablename__ = "users"

    id            = Column(Integer, primary_key=True, index=True)
    email         = Column(String(255), unique=True, nullable=False, index=True)
    full_name     = Column(String(100), nullable=False)
    hashed_password = Column(String(255), nullable=False)
    currency      = Column(String(3), nullable=False, default='INR')
    is_active     = Column(Boolean, nullable=False, default=True)
    created_at    = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at    = Column(DateTime, server_default=func.now(),
                           onupdate=func.now(), nullable=False)

    # ── Relationships ─────────────────────────────────────────────────────────
    # `back_populates` wires the reverse side of each relationship.
    # `cascade="all, delete-orphan"` cleans up child rows when the user is deleted.
    bank_accounts     = relationship("BankAccount",          back_populates="user",
                                     cascade="all, delete-orphan")
    investment_holdings = relationship("InvestmentHolding",  back_populates="user",
                                       cascade="all, delete-orphan")
    cashflow_recurring  = relationship("CashflowRecurringItem", back_populates="user",
                                        cascade="all, delete-orphan")
    cashflow_transactions = relationship("CashflowTransaction", back_populates="user",
                                          cascade="all, delete-orphan")
    debts             = relationship("Debt",                 back_populates="user",
                                     cascade="all, delete-orphan")
    goals             = relationship("Goal",                 back_populates="user",
                                     cascade="all, delete-orphan")
