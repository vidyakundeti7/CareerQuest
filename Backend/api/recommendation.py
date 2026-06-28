from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.db import get_db
from database.user_model import get_user

from agents.recommendation_agent import (
    get_recommendations
)

from schemas.recommendation_schema import (
    RecommendationResponse
)

router = APIRouter()


@router.get(
    "/recommendation/{user_id}",
    response_model=RecommendationResponse
)
def recommendation(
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

    current_career = (
        user.current_career
        if user.current_career
        else "Engineer"
    )

    recommendations = get_recommendations(
        user.age,
        current_career
    )

    return {
        "user_id": user.id,
        "name": user.name,
        "age": user.age,
        "current_career": current_career,
        "recommendations": recommendations[
            "recommendedCareers"
        ]
    }