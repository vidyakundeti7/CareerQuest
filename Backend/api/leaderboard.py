from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.db import get_db
from database.leaderboard_model import get_leaderboard

from schemas.leaderboard_schema import (
    LeaderboardResponse
)

router = APIRouter()


@router.get(
    "/leaderboard",
    response_model=LeaderboardResponse
)
def leaderboard(
    db: Session = Depends(get_db)
):

    users = get_leaderboard(db)

    result = []

    for rank, user in enumerate(
        users,
        start=1
    ):

        result.append({
            "rank": rank,
            "id": user.id,
            "name": user.name,
            "age": user.age,
            "xp": user.xp,
            "level": user.level,
            "missions": user.missions,
            "badge": user.badge
        })

    return {
        "total_users": len(users),
        "leaderboard": result
    }