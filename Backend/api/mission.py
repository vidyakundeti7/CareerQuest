from fastapi import (
    APIRouter,
    HTTPException,
    Depends
)

from sqlalchemy.orm import Session

from schemas.mission_schema import (
    MissionRequest,
    MissionResponse
)

from agents.mission_agent import (
    create_mission as generate_mission
)

from database.db import get_db

from database.mission_model import (
    create_mission
)

router = APIRouter()


@router.post(
    "/mission",
    response_model=MissionResponse
)
def mission(
    data: MissionRequest,
    db: Session = Depends(get_db)
):
    try:

        # Generate mission using Gemini
        generated_mission = generate_mission(data)

        # Safe fallback
        if (
            "toyHardwareTarget"
            not in generated_mission
        ):
            generated_mission[
                "toyHardwareTarget"
            ] = "none"

        # Save mission to SQLite
        create_mission(
            db,
            generated_mission
        )

        # Return mission to frontend
        return generated_mission

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )