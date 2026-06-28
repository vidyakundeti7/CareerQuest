from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from schemas.dashboard_schema import DashboardResponse
from database.db import SessionLocal
from database.models.user import User
from agents.progress_agent import calculate_progress

router = APIRouter()


@router.get(
    "/{user_id}",
    response_model=DashboardResponse
)
def get_dashboard(user_id: int):

    db: Session = SessionLocal()

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        db.close()
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    progress = calculate_progress(user.xp)

    achievement_count = 0

    if user.missions >= 1:
        achievement_count += 1

    if user.missions >= 5:
        achievement_count += 1

    if user.level >= 2:
        achievement_count += 1

    if user.level >= 5:
        achievement_count += 1

    if user.level >= 10:
        achievement_count += 1

    response = {
        "id": user.id,
        "name": user.name,
        "age": user.age,
        "xp": user.xp,
        "level": progress["level"],
        "badge": progress["badge"],
        "missions": user.missions,
        "streak": user.streak,
        "progress_percentage": progress["progress_percentage"],
        "xp_to_next_level": progress["xp_to_next_level"],
        "total_achievements": achievement_count,
        "total_history": 0,
        "last_active_date": user.last_active_date
    }

    db.close()

    return response