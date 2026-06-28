from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from datetime import date, datetime

from schemas.register_schema import (
    RegisterRequest,
    RegisterResponse
)

from database.db import get_db

from database.user_model import (
    create_user,
    get_user_by_name
)

router = APIRouter()


@router.post(
    "/register",
    response_model=RegisterResponse
)
def register_user(
    data: RegisterRequest,
    db: Session = Depends(get_db)
):

    existing_user = get_user_by_name(
        db,
        data.name
    )

    if existing_user:
        return existing_user

    user_data = {
        "name": data.name,
        "age": data.age,
        "xp": 0,
        "level": 1,
        "missions": 0,
        "streak": 1,
        "badge": "Career Explorer",
        "current_career": "",
        "last_active_date": str(date.today()),
        "created_at": datetime.now().isoformat()
    }

    return create_user(
        db,
        user_data
    )