"""
schemas/investment.py
─────────────────────
Pydantic v2 schemas for investment holding endpoints.

BUG FIXES vs original:
  • InvestmentCreate/Response: renamed `symbol` → `ticker_symbol`, `name` →
    `asset_name`, `purchased_at` → `purchased_on` to match ORM model columns;
    removed non-existent `currency` column (not in the DDL or model).
  • InvestmentCreate: removed `"other"` from asset_type — not in DDL enum.
  • P&L fields (invested_value, current_value, unrealised_pnl, pnl_pct) are
    now computed by the service from the holdings table directly, rather than
    from vw_investment_pnl which aggregates by asset_type (not per-holding).
"""

from datetime import date, datetime
from decimal import Decimal
from typing import Literal, Optional

from pydantic import BaseModel, Field


# ── Holding ───────────────────────────────────────────────────────────────────

class InvestmentCreate(BaseModel):
    asset_type:    Literal["stock", "mutual_fund", "etf", "crypto"]   # removed "other"
    ticker_symbol: str     = Field(..., min_length=1, max_length=20)  # was `symbol`
    asset_name:    str     = Field(..., min_length=1, max_length=150) # was `name`
    exchange:      Optional[str] = Field(None, max_length=20)
    quantity:      Decimal = Field(..., gt=0)
    avg_buy_price: Decimal = Field(..., gt=0)
    current_price: Decimal = Field(..., gt=0)
    purchased_on:  date                                               # was `purchased_at`


class PriceUpdateRequest(BaseModel):
    current_price: Decimal = Field(..., gt=0)


class InvestmentResponse(BaseModel):
    """
    Per-holding response enriched with P&L fields computed by the service.
    The old schema queried vw_investment_pnl which GROUPS by asset_type —
    so it returned aggregate rows, not individual holdings, making it
    impossible to populate `id`, `ticker_symbol`, etc. correctly.
    """
    id:              int
    user_id:         int
    asset_type:      str
    ticker_symbol:   str       # was `symbol`
    asset_name:      str       # was `name`
    exchange:        Optional[str]
    quantity:        Decimal
    avg_buy_price:   Decimal
    current_price:   Decimal
    purchased_on:    date      # was `purchased_at`
    # Computed P&L fields (injected by investment_service)
    invested_value:  Optional[Decimal] = None
    current_value:   Optional[Decimal] = None
    unrealised_pnl:  Optional[Decimal] = None
    pnl_pct:         Optional[Decimal] = None
    last_price_update: Optional[datetime] = None
    updated_at:      Optional[datetime]  = None

    model_config = {"from_attributes": True}