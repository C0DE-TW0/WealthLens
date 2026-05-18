"""
services/goal_service.py
────────────────────────
Business logic for financial goals and contributions.

BUG FIXES vs original:
  • add_contribution: was checking `goal.status != "active"` — the model has
    no `status` column. The DDL uses `is_achieved BOOLEAN`. Fixed to check
    `goal.is_achieved == True`.
  • add_contribution: was setting `goal.status = "achieved"` — same
    non-existent column. Fixed to `goal.is_achieved = True`.
  • _attach_progress: updated to read `is_achieved` (boolean) instead of the
    non-existent `status` string.
"""

from decimal import Decimal
from typing import Any, Dict, List

from fastapi import HTTPException, status
from sqlalchemy import text
from sqlalchemy.orm import Session

from models.goal import Goal, GoalContribution
from schemas.goal import GoalContributionCreate, GoalCreate


# ── Helper ────────────────────────────────────────────────────────────────────

def _attach_progress(goal: Goal) -> Dict[str, Any]:
    """
    Convert a Goal ORM object to a dict and inject `progress_pct`.
    `progress_pct` matches the STORED generated column in MySQL;
    we recompute it in Python so the service layer is self-contained.
    """
    data = {c.name: getattr(goal, c.name) for c in goal.__table__.columns}
    if goal.target_amount and goal.target_amount > 0:
        data["progress_pct"] = round(
            (goal.current_amount / goal.target_amount) * 100, 2
        )
    else:
        data["progress_pct"] = Decimal("0.00")
    return data


# ── Goals ─────────────────────────────────────────────────────────────────────

def get_goals(db: Session, user_id: int) -> List[Dict[str, Any]]:
    goals = (
        db.query(Goal)
        .filter(Goal.user_id == user_id)
        .order_by(Goal.created_at.desc())
        .all()
    )
    return [_attach_progress(g) for g in goals]


def create_goal(db: Session, user_id: int, data: GoalCreate) -> Dict[str, Any]:
    goal = Goal(user_id=user_id, **data.model_dump())
    db.add(goal)
    db.commit()
    db.refresh(goal)
    return _attach_progress(goal)


def get_goal_or_404(db: Session, goal_id: int, user_id: int) -> Goal:
    goal = (
        db.query(Goal)
        .filter(Goal.id == goal_id, Goal.user_id == user_id)
        .first()
    )
    if not goal:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Goal not found.")
    return goal


# ── Goal Contributions ────────────────────────────────────────────────────────

def add_contribution(
    db: Session, goal_id: int, user_id: int, data: GoalContributionCreate
) -> GoalContribution:
    """
    Record a contribution and update current_amount.
    Rejects contributions to already-achieved goals.
    """
    goal = get_goal_or_404(db, goal_id, user_id)

    # BUG FIX: was `goal.status != "active"` — model has `is_achieved` boolean
    if goal.is_achieved:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot contribute to a goal that has already been achieved.",
        )

    contribution = GoalContribution(goal_id=goal_id, **data.model_dump())
    db.add(contribution)

    goal.current_amount += data.amount

    # BUG FIX: was `goal.status = "achieved"` — model has `is_achieved` boolean
    if goal.current_amount >= goal.target_amount:
        goal.is_achieved = True

    db.commit()
    db.refresh(contribution)
    return contribution


# ── Net Worth ─────────────────────────────────────────────────────────────────

def get_net_worth(db: Session, user_id: int) -> Dict[str, Any]:
    """
    Query vw_net_worth for the user's full asset/liability breakdown.
    """
    row = db.execute(
        text("SELECT * FROM vw_net_worth WHERE user_id = :uid"),
        {"uid": user_id},
    ).mappings().first()

    if not row:
        return {
            "total_bank_balance":     Decimal("0.00"),
            "total_investment_value": Decimal("0.00"),
            "total_goal_savings":     Decimal("0.00"),
            "total_outstanding_debt": Decimal("0.00"),
            "net_worth":              Decimal("0.00"),
        }

    return dict(row)