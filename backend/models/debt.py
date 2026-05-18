"""
models/debt.py
──────────────
ORM models for `debts` and `debt_payments` tables.

A Debt represents a loan or credit card balance.
DebtPayments log EMI / ad-hoc repayments and reduce the outstanding balance.
"""

from sqlalchemy import (Column, Date, DateTime, Enum, ForeignKey,
                        Integer, Numeric, String, Text)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from database import Base


class Debt(Base):
    __tablename__ = "debts"

    id                  = Column(Integer, primary_key=True, index=True)
    user_id             = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"),
                                 nullable=False, index=True)
    debt_name           = Column(String(100), nullable=False)
    debt_type           = Column(
        Enum("home_loan", "car_loan", "personal_loan", "education_loan",
             "credit_card", "other", name="debt_type"),
        nullable=False,
    )
    lender              = Column(String(100), nullable=False)
    principal_amount    = Column(Numeric(15, 2), nullable=False)
    outstanding_balance = Column(Numeric(15, 2), nullable=False)
    interest_rate       = Column(Numeric(6, 3), nullable=False)
    emi_amount          = Column(Numeric(15, 2), nullable=True)
    emi_day             = Column(Integer, nullable=True)
    start_date          = Column(Date, nullable=False)
    end_date            = Column(Date, nullable=True)
    is_closed           = Column(Integer, nullable=False, default=0)
    created_at          = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at          = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    # ── Relationships ─────────────────────────────────────────────────────────
    user     = relationship("User", back_populates="debts")
    payments = relationship("DebtPayment", back_populates="debt",
                            cascade="all, delete-orphan",
                            order_by="DebtPayment.payment_date.desc()")


class DebtPayment(Base):
    __tablename__ = "debt_payments"

    id                = Column(Integer, primary_key=True, index=True)
    debt_id           = Column(Integer, ForeignKey("debts.id", ondelete="CASCADE"),
                               nullable=False, index=True)
    payment_date      = Column(Date, nullable=False)
    amount_paid       = Column(Numeric(15, 2), nullable=False)
    principal_portion = Column(Numeric(15, 2), nullable=False, default=0)
    interest_portion  = Column(Numeric(15, 2), nullable=False, default=0)
    balance_after     = Column(Numeric(15, 2), nullable=False)
    notes             = Column(String(255), nullable=True)
    created_at        = Column(DateTime, server_default=func.now(), nullable=False)

    # ── Relationships ─────────────────────────────────────────────────────────
    debt = relationship("Debt", back_populates="payments")
