"""
models/goal.py
──────────────
ORM models for `goals` and `goal_contributions` tables.

A Goal is a savings target (emergency fund, house down-payment, etc.).
GoalContributions track each deposit toward that target.
"""

from sqlalchemy import (Column, Date, DateTime, Enum, ForeignKey,
                        Integer, Numeric, String, Text)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from database import Base


class Goal(Base):
    __tablename__ = "goals"

    id             = Column(Integer, primary_key=True, index=True)
    user_id        = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"),
                            nullable=False, index=True)
    goal_name      = Column(String(100), nullable=False)
    goal_type      = Column(
        Enum("emergency_fund", "vacation", "down_payment", "education",
             "retirement", "gadget", "other", name="goal_type"),
        nullable=False,
        default="other",
    )
    target_amount  = Column(Numeric(15, 2), nullable=False)
    current_amount = Column(Numeric(15, 2), nullable=False, default=0)
    target_date    = Column(Date, nullable=True)
    is_achieved    = Column(Integer, nullable=False, default=0)
    icon           = Column(String(50), nullable=True)
    notes          = Column(Text, nullable=True)
    created_at     = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at     = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    # ── Relationships ─────────────────────────────────────────────────────────
    user          = relationship("User", back_populates="goals")
    contributions = relationship("GoalContribution", back_populates="goal",
                                 cascade="all, delete-orphan",
                                 order_by="GoalContribution.contributed_on.desc()")


class GoalContribution(Base):
    __tablename__ = "goal_contributions"

    id             = Column(Integer, primary_key=True, index=True)
    goal_id        = Column(Integer, ForeignKey("goals.id", ondelete="CASCADE"),
                            nullable=False, index=True)
    contributed_on = Column(Date, nullable=False)
    amount         = Column(Numeric(15, 2), nullable=False)
    notes          = Column(String(255), nullable=True)
    created_at     = Column(DateTime, server_default=func.now(), nullable=False)

    # ── Relationships ─────────────────────────────────────────────────────────
    goal = relationship("Goal", back_populates="contributions")
