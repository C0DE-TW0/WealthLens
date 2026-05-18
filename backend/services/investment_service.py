"""
services/investment_service.py
───────────────────────────────
Business logic for investment holdings and price updates.

BUG FIXES vs original:
  • get_holdings_with_pnl: was querying vw_investment_pnl, which GROUPS BY
    (user_id, asset_type). This view returns one aggregate row per asset class,
    not one row per holding — so `id`, `ticker_symbol`, etc. were never in the
    result, and InvestmentResponse.model_validate() would blow up. Fixed to
    query the investment_holdings table directly and compute P&L in Python.
    (The MySQL STORED generated columns exist in the DB, but they're not mapped
    in the SQLAlchemy model; computing in Python is equivalent and portable.)

  • update_price: InvestmentPriceHistory constructor was called with
    `price=new_price` — the model column is `closing_price`. This caused a
    SQLAlchemy "unexpected keyword argument" error on every price update.
"""

from decimal import Decimal, ROUND_HALF_UP
from typing import Any, Dict, List

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models.investment import InvestmentHolding, InvestmentPriceHistory
from schemas.investment import InvestmentCreate


# ── Holdings ──────────────────────────────────────────────────────────────────

def get_holdings_with_pnl(db: Session, user_id: int) -> List[Dict[str, Any]]:
    """
    Fetch all holdings for the user and attach computed P&L fields.

    BUG FIX: old code queried vw_investment_pnl which aggregates by asset_type,
    not per holding — making individual id/symbol lookups impossible.
    """
    holdings = (
        db.query(InvestmentHolding)
        .filter(InvestmentHolding.user_id == user_id)
        .order_by(InvestmentHolding.created_at.desc())
        .all()
    )

    result = []
    for h in holdings:
        invested = (h.quantity * h.avg_buy_price).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        current = (h.quantity * h.current_price).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        pnl = current - invested
        pnl_pct = (
            (pnl / invested * 100).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            if invested else Decimal("0.00")
        )

        # Build a plain dict from model column values (matches InvestmentResponse fields)
        row = {col.name: getattr(h, col.name) for col in h.__table__.columns}
        row.update({
            "invested_value": invested,
            "current_value":  current,
            "unrealised_pnl": pnl,
            "pnl_pct":        pnl_pct,
        })
        result.append(row)

    return result


def create_holding(db: Session, user_id: int, data: InvestmentCreate) -> InvestmentHolding:
    holding = InvestmentHolding(user_id=user_id, **data.model_dump())
    db.add(holding)
    db.commit()
    db.refresh(holding)
    return holding


def get_holding_or_404(
    db: Session, holding_id: int, user_id: int
) -> InvestmentHolding:
    holding = (
        db.query(InvestmentHolding)
        .filter(
            InvestmentHolding.id == holding_id,
            InvestmentHolding.user_id == user_id,
        )
        .first()
    )
    if not holding:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Investment holding not found.")
    return holding


def update_price(
    db: Session, holding_id: int, user_id: int, new_price: Decimal
) -> InvestmentHolding:
    """
    Update current_price on the holding and record a price history snapshot.
    """
    from datetime import date

    holding = get_holding_or_404(db, holding_id, user_id)

    # BUG FIX: was `price=new_price` — the model column is `closing_price`
    snapshot = InvestmentPriceHistory(
        holding_id=holding.id,
        price_date=date.today(),
        closing_price=new_price,   # fixed from `price=`
    )
    db.add(snapshot)

    holding.current_price = new_price

    db.commit()
    db.refresh(holding)
    return holding