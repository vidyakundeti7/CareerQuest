from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.db import get_db
from database.user_model import get_user

from schemas.achievement_schema import (
    AchievementResponse
)

router = APIRouter()


@router.get(
    "/achievements/{user_id}",
    response_model=AchievementResponse
)
def get_achievements(
    user_id: int,
    db: Session = Depends(get_db)
):

    user = get_user(
        db,
        user_id
    )

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    achievements = []

    if user.missions >= 1:
        achievements.append({
            "title": "First Mission Completed",
            "icon": "🎯"
        })

    if user.missions >= 5:
        achievements.append({
            "title": "Mission Explorer",
            "icon": "🚀"
        })

    if user.missions >= 10:
        achievements.append({
            "title": "Mission Master",
            "icon": "🏆"
        })

    if user.level >= 2:
        achievements.append({
            "title": "Level Up Hero",
            "icon": "⭐"
        })

    if user.level >= 5:
        achievements.append({
            "title": "Senior Explorer",
            "icon": "🌟"
        })

    if user.level >= 10:
        achievements.append({
            "title": "Master Explorer",
            "icon": "👑"
        })

    if user.streak >= 7:
        achievements.append({
            "title": "7 Day Streak",
            "icon": "🔥"
        })

    return {
        "user_id": user.id,
        "name": user.name,
        "totalAchievements": len(achievements),
        "achievements": achievements
    }