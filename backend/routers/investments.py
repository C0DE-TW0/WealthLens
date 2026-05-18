"""
routers/investments.py
──────────────────────
Investment holding endpoints.

P&L is read from `vw_investment_pnl` — the view owns that calculation.
"""

from typing import Any, Dict, List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from dependencies import get_current_user, get_db
from models.user import User
from schemas.investment import InvestmentCreate, InvestmentResponse, PriceUpdateRequest
from services import investment_service

router = APIRouter(prefix="/investments", tags=["Investments"])


@router.get(
    "/holdings",
    response_model=List[InvestmentResponse],
    summary="List all holdings with unrealised P&L",
)
def list_holdings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Returns all holdings enriched with P&L data from `vw_investment_pnl`.

    Computed fields returned per holding:
    - `invested_value`  = quantity × avg_buy_price
    - `current_value`   = quantity × current_price
    - `unrealised_pnl`  = current_value − invested_value
    - `pnl_pct`         = unrealised_pnl / invested_value × 100
    """
    rows = investment_service.get_holdings_with_pnl(db, current_user.id)
    return [InvestmentResponse.model_validate(r) for r in rows]


@router.get(
    "",
    response_model=List[InvestmentResponse],
    summary="List all holdings with unrealised P&L",
    include_in_schema=False,
)
def list_investments(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Legacy endpoint — use /investments/holdings instead."""
    rows = investment_service.get_holdings_with_pnl(db, current_user.id)
    return [InvestmentResponse.model_validate(r) for r in rows]


@router.post(
    "",
    response_model=InvestmentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Add a new investment holding",
)
def add_investment(
    payload: InvestmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    holding = investment_service.create_holding(db, current_user.id, payload)
    # Re-fetch via the view so P&L fields are populated in the response.
    rows = investment_service.get_holdings_with_pnl(db, current_user.id)
    match = next((r for r in rows if r["id"] == holding.id), None)
    return InvestmentResponse.model_validate(match or holding)


@router.patch(
    "/{holding_id}/price",
    response_model=InvestmentResponse,
    summary="Update the current market price of a holding",
)
def update_price(
    holding_id: int,
    payload: PriceUpdateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Overwrites `current_price` and appends a row to `investment_price_history`.
    Returns **404** if the holding is not found.
    """
    holding = investment_service.update_price(
        db, holding_id, current_user.id, payload.current_price
    )
    rows = investment_service.get_holdings_with_pnl(db, current_user.id)
    match = next((r for r in rows if r["id"] == holding.id), None)
    return InvestmentResponse.model_validate(match or holding)
