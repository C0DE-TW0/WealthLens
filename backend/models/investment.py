"""
models/investment.py
────────────────────
ORM models for `investment_holdings` and `investment_price_history` tables.

A Holding represents a position in a security (stock, MF unit, etc.).
PriceHistory tracks historical and current prices for P&L calculation.
"""

from sqlalchemy import (Column, Date, DateTime, Enum, ForeignKey,
                        Integer, Numeric, String)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from database import Base


class InvestmentHolding(Base):
    __tablename__ = "investment_holdings"

    id                = Column(Integer, primary_key=True, index=True)
    user_id           = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"),
                               nullable=False, index=True)
    asset_type        = Column(
        Enum("stock", "mutual_fund", "etf", "crypto", name="asset_type"),
        nullable=False,
    )
    ticker_symbol     = Column(String(20), nullable=False)
    asset_name        = Column(String(150), nullable=False)
    exchange          = Column(String(20), nullable=True)
    quantity          = Column(Numeric(18, 4), nullable=False)
    avg_buy_price     = Column(Numeric(15, 4), nullable=False)
    current_price     = Column(Numeric(15, 4), nullable=False)
    purchased_on      = Column(Date, nullable=False)
    last_price_update = Column(DateTime, server_default=func.now(), nullable=False)
    created_at        = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at        = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    # ── Relationships ─────────────────────────────────────────────────────────
    user            = relationship("User", back_populates="investment_holdings")
    price_history   = relationship("InvestmentPriceHistory",
                                   back_populates="holding",
                                   cascade="all, delete-orphan",
                                   order_by="InvestmentPriceHistory.price_date.desc()")


class InvestmentPriceHistory(Base):
    __tablename__ = "investment_price_history"

    id           = Column(Integer, primary_key=True, index=True)
    holding_id   = Column(Integer, ForeignKey("investment_holdings.id", ondelete="CASCADE"),
                          nullable=False, index=True)
    price_date   = Column(Date, nullable=False)
    closing_price = Column(Numeric(15, 4), nullable=False)

    # ── Relationships ─────────────────────────────────────────────────────────
    holding = relationship("InvestmentHolding", back_populates="price_history")
