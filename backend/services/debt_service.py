"""
services/debt_service.py
────────────────────────
Business logic for debts and EMI payments.

BUG FIXES vs original:
  • get_debts: was filtering `Debt.status == "active"` — the model has no
    `status` column. The DDL uses `is_closed BOOLEAN`. Fixed to
    `Debt.is_closed == False`.
  • log_payment: was setting `debt.status = "closed"` — same non-existent
    column. Fixed to `debt.is_closed = True`.
"""

from typing import List

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models.debt import Debt, DebtPayment
from schemas.debt import DebtCreate, DebtPaymentCreate


# ── Debts ─────────────────────────────────────────────────────────────────────

def get_debts(db: Session, user_id: int) -> List[Debt]:
    """Return all active debts for the user, ordered by outstanding balance desc."""
    return (
        db.query(Debt)
        .filter(
            Debt.user_id == user_id,
            Debt.is_closed == False,   # BUG FIX: was `Debt.status == "active"`
        )
        .order_by(Debt.outstanding_balance.desc())
        .all()
    )


def create_debt(db: Session, user_id: int, data: DebtCreate) -> Debt:
    debt = Debt(user_id=user_id, **data.model_dump())
    db.add(debt)
    db.commit()
    db.refresh(debt)
    return debt


def get_debt_or_404(db: Session, debt_id: int, user_id: int) -> Debt:
    debt = (
        db.query(Debt)
        .filter(Debt.id == debt_id, Debt.user_id == user_id)
        .first()
    )
    if not debt:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Debt not found.")
    return debt


# ── Debt Payments ─────────────────────────────────────────────────────────────

def log_payment(
    db: Session, debt_id: int, user_id: int, data: DebtPaymentCreate
) -> DebtPayment:
    """
    Record an EMI payment and reduce the outstanding balance.
    If balance reaches zero, the debt is automatically closed.
    """
    debt = get_debt_or_404(db, debt_id, user_id)

    if data.amount_paid > debt.outstanding_balance:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                f"Payment of {data.amount_paid} exceeds the outstanding "
                f"balance of {debt.outstanding_balance}."
            ),
        )

    payment = DebtPayment(debt_id=debt_id, **data.model_dump())
    db.add(payment)

    debt.outstanding_balance -= data.amount_paid
    if debt.outstanding_balance <= 0:
        debt.outstanding_balance = 0
        debt.is_closed = True   # BUG FIX: was `debt.status = "closed"` (non-existent column)

    db.commit()
    db.refresh(payment)
    return payment