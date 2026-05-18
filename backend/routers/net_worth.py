"""
routers/net_worth.py
────────────────────
Net worth snapshot endpoint — queries `vw_net_worth`.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from dependencies import get_current_user, get_db
from models.user import User
from schemas.goal import NetWorthResponse
from services import goal_service

router = APIRouter(prefix="/net-worth", tags=["Net Worth"])


@router.get(
    "",
    response_model=NetWorthResponse,
    summary="Get full net worth breakdown",
)
def get_net_worth(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Returns the user's aggregated financial position from `vw_net_worth`:

    | Field                  | Description                         |
    |------------------------|-------------------------------------|
    | total_bank_balance     | Sum of all bank account balances    |
    | total_investment_value | Market value of all holdings        |
    | total_goal_savings     | Sum of current_amount across goals  |
    | total_outstanding_debt | Sum of outstanding debt balances    |
    | net_worth              | Assets − Liabilities                |
    """
    return goal_service.get_net_worth(db, current_user.id)
