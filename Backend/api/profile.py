from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.db import get_db
from database.user_model import get_user
from database.history_model import get_user_history

from agents.progress_agent import calculate_progress

from schemas.profile_schema import ProfileResponse

router = APIRouter()


@router.get(
    "/profile/{user_id}",
    response_model=ProfileResponse
)
def get_profile(
    user_id: int,
    db: Session = Depends(get_db)
):

    user = get_user(db, user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    progress = calculate_progress(
        user.xp
    )

    achievement_count = 0

    if user.missions >= 1:
        achievement_count += 1

    if user.missions >= 5:
        achievement_count += 1

    if user.missions >= 10:
        achievement_count += 1

    if user.level >= 2:
        achievement_count += 1

    if user.level >= 5:
        achievement_count += 1

    if user.level >= 10:
        achievement_count += 1

    history = get_user_history(
        db,
        user_id
    )

    return {
        "id": user.id,
        "name": user.name,
        "age": user.age,
        "xp": user.xp,
        "level": progress["level"],
        "missions": user.missions,
        "streak": user.streak,
        "badge": progress["badge"],
        "progress_percentage": progress["progress_percentage"],
        "xp_to_next_level": progress["xp_to_next_level"],
        "total_achievements": achievement_count,
        "total_history": len(history),
        "last_active_date": user.last_active_date
    }