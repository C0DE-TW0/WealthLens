"""
routers/debts.py
────────────────
Debt and EMI payment endpoints.
"""

from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from dependencies import get_current_user, get_db
from models.user import User
from schemas.debt import DebtCreate, DebtPaymentCreate, DebtPaymentResponse, DebtResponse
from services import debt_service

router = APIRouter(prefix="/debts", tags=["Debts"])


@router.get(
    "",
    response_model=List[DebtResponse],
    summary="List all active debts with outstanding balance",
)
def list_debts(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Returns active debts only, sorted by outstanding balance descending."""
    return debt_service.get_debts(db, current_user.id)


@router.post(
    "",
    response_model=DebtResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Add a new debt / loan",
)
def add_debt(
    payload: DebtCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return debt_service.create_debt(db, current_user.id, payload)


@router.post(
    "/{debt_id}/payments",
    response_model=DebtPaymentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Log an EMI / ad-hoc payment against a debt",
)
def log_payment(
    debt_id: int,
    payload: DebtPaymentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Records the payment and reduces `outstanding_balance`.
    If the balance reaches zero the debt is automatically marked **closed**.

    Returns **400** if the payment amount exceeds the outstanding balance.
    Returns **404** if the debt is not found.
    """
    return debt_service.log_payment(db, debt_id, current_user.id, payload)
