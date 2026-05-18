"""
services/cashflow_service.py
─────────────────────────────
Business logic for recurring items, cashflow transactions, and monthly summary.

BUG FIXES vs original:
  • get_recurring_items: was ordering by `CashflowRecurringItem.name` which
    does not exist — fixed to `CashflowRecurringItem.item_name`.
  • get_transactions: was filtering on `CashflowTransaction.transaction_date`
    which does not exist — fixed to `CashflowTransaction.txn_date`.
  • get_monthly_summary: was SELECTing `net_cashflow` from vw_monthly_cashflow
    which does not exist in that view — the view uses `net_savings`. This caused
    a runtime KeyError / silent empty column.
"""

import calendar
from datetime import date
from typing import Any, Dict, List, Optional

from sqlalchemy import text
from sqlalchemy.orm import Session

from models.cashflow import CashflowRecurringItem, CashflowTransaction
from schemas.cashflow import CashflowTransactionCreate, RecurringItemCreate


# ── Recurring Items ───────────────────────────────────────────────────────────

def get_recurring_items(db: Session, user_id: int) -> List[CashflowRecurringItem]:
    return (
        db.query(CashflowRecurringItem)
        .filter(CashflowRecurringItem.user_id == user_id)
        .order_by(CashflowRecurringItem.item_name)   # BUG FIX: was `.name` (non-existent)
        .all()
    )


def create_recurring_item(
    db: Session, user_id: int, data: RecurringItemCreate
) -> CashflowRecurringItem:
    item = CashflowRecurringItem(user_id=user_id, **data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


# ── Cashflow Transactions ─────────────────────────────────────────────────────

def get_transactions(
    db: Session,
    user_id: int,
    month: Optional[str] = None,   # format: "YYYY-MM"
) -> List[CashflowTransaction]:
    """
    Return all cashflow transactions for the user.
    If `month` is provided (e.g. "2025-05"), filter to that calendar month.
    """
    query = db.query(CashflowTransaction).filter(
        CashflowTransaction.user_id == user_id
    )

    if month:
        try:
            year, mon = int(month[:4]), int(month[5:7])
        except (ValueError, IndexError):
            pass  # Invalid format — return unfiltered
        else:
            last_day = calendar.monthrange(year, mon)[1]
            start = date(year, mon, 1)
            end   = date(year, mon, last_day)
            # BUG FIX: was `CashflowTransaction.transaction_date` (non-existent)
            query = query.filter(
                CashflowTransaction.txn_date >= start,
                CashflowTransaction.txn_date <= end,
            )

    return query.order_by(CashflowTransaction.txn_date.desc()).all()  # BUG FIX here too


def create_transaction(
    db: Session, user_id: int, data: CashflowTransactionCreate
) -> CashflowTransaction:
    txn = CashflowTransaction(user_id=user_id, **data.model_dump())
    db.add(txn)
    db.commit()
    db.refresh(txn)
    return txn


# ── Monthly Summary ───────────────────────────────────────────────────────────

def get_monthly_summary(
    db: Session, user_id: int, months: int = 6
) -> List[Dict[str, Any]]:
    """
    Query vw_monthly_cashflow for the last `months` calendar months.
    Returns in chronological order so charts render left-to-right.

    View columns: user_id, month (YYYY-MM), total_income, total_expense,
                  net_savings   ← BUG FIX: old code queried `net_cashflow`
    """
    rows = db.execute(
        text("""
            SELECT month, total_income, total_expense, net_savings
            FROM   vw_monthly_cashflow
            WHERE  user_id = :uid
            ORDER  BY month DESC
            LIMIT  :lim
        """),                            # BUG FIX: `net_cashflow` → `net_savings`
        {"uid": user_id, "lim": months},
    ).mappings().all()

    return [dict(row) for row in reversed(rows)]