from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.db import get_db
from database.user_model import get_user
from database.history_model import get_user_history

from schemas.history_schema import HistoryResponse

router = APIRouter()


@router.get(
    "/history/{user_id}",
    response_model=HistoryResponse
)
def history(
    user_id: int,
    db: Session = Depends(get_db)
):

    user = get_user(db, user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    results = get_user_history(
        db,
        user_id
    )

    history = []

    for item in results:

        history.append({
            "mission_title": item.mission_title,
            "score": item.score,
            "xp_earned": item.xp_earned,
            "feedback": item.feedback,
            "completed": item.completed,
            "completed_at": item.completed_at
        })

    return {
        "user_id": user_id,
        "total_missions": len(history),
        "history": history
    }