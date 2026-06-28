from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from database.db import get_db

from schemas.evaluate_schema import (
    EvaluateRequest,
    EvaluateResponse
)

from agents.evaluation_agent import (
    evaluate_mission
)

router = APIRouter()


@router.post(
    "/evaluate",
    response_model=EvaluateResponse
)
def evaluate_task(
    data: EvaluateRequest,
    db: Session = Depends(get_db)
):

    result = evaluate_mission(
        db=db,
        user_id=data.user_id,
        xp_earned=data.xp_earned,
        score=data.score
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return result