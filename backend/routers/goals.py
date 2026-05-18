"""
routers/goals.py
────────────────
Financial goal and contribution endpoints.
"""

from typing import Any, Dict, List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from dependencies import get_current_user, get_db
from models.user import User
from schemas.goal import (GoalContributionCreate, GoalContributionResponse,
                           GoalCreate, GoalResponse)
from services import goal_service

router = APIRouter(prefix="/goals", tags=["Goals"])


@router.get(
    "",
    response_model=List[GoalResponse],
    summary="List all financial goals with progress percentage",
)
def list_goals(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Returns all goals enriched with `progress_pct`
    (current_amount / target_amount × 100).
    """
    rows = goal_service.get_goals(db, current_user.id)
    return [GoalResponse.model_validate(r) for r in rows]


@router.post(
    "",
    response_model=GoalResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new financial goal",
)
def create_goal(
    payload: GoalCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    row = goal_service.create_goal(db, current_user.id, payload)
    return GoalResponse.model_validate(row)


@router.post(
    "/{goal_id}/contribute",
    response_model=GoalContributionResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Add a contribution to a goal",
)
def contribute(
    goal_id: int,
    payload: GoalContributionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Increments `goal.current_amount` and logs the contribution.
    Auto-marks the goal as **achieved** if the target is met.

    Returns **400** if the goal is already achieved or cancelled.
    Returns **404** if the goal is not found.
    """
    return goal_service.add_contribution(db, goal_id, current_user.id, payload)
