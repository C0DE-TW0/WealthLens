"""
routers/cashflow.py
───────────────────
Cashflow endpoints: recurring items, transactions, and monthly summary.
"""

from typing import List, Optional

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from dependencies import get_current_user, get_db
from models.user import User
from schemas.cashflow import (CashflowTransactionCreate,
                               CashflowTransactionResponse, MonthlySummary,
                               RecurringItemCreate, RecurringItemResponse)
from services import cashflow_service

router = APIRouter(prefix="/cashflow", tags=["Cashflow"])


# ── Recurring Items ───────────────────────────────────────────────────────────

@router.get(
    "/recurring",
    response_model=List[RecurringItemResponse],
    summary="List all recurring income/expense items",
)
def list_recurring(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return cashflow_service.get_recurring_items(db, current_user.id)


@router.post(
    "/recurring",
    response_model=RecurringItemResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Add a recurring income or expense",
)
def add_recurring(
    payload: RecurringItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return cashflow_service.create_recurring_item(db, current_user.id, payload)


# ── Cashflow Transactions ─────────────────────────────────────────────────────

@router.get(
    "/transactions",
    response_model=List[CashflowTransactionResponse],
    summary="List cashflow transactions with optional month filter",
)
def list_transactions(
    month: Optional[str] = Query(
        None,
        description="Filter to a specific month in YYYY-MM format, e.g. `2025-05`",
        pattern=r"^\d{4}-\d{2}$",
    ),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return cashflow_service.get_transactions(db, current_user.id, month)


@router.post(
    "/transactions",
    response_model=CashflowTransactionResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Log a cashflow transaction",
)
def add_transaction(
    payload: CashflowTransactionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return cashflow_service.create_transaction(db, current_user.id, payload)


# ── Monthly Summary ───────────────────────────────────────────────────────────

@router.get(
    "/summary",
    response_model=List[MonthlySummary],
    summary="Monthly income vs expense summary (last 6 months)",
)
def monthly_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Queries `vw_monthly_cashflow` and returns the last 6 months in
    chronological order — ready for a bar/line chart on the frontend.
    """
    return cashflow_service.get_monthly_summary(db, current_user.id)
