import json

from sqlalchemy.orm import Session

from database.models.mission import Mission


def create_mission(
    db: Session,
    mission_data: dict
):

    mission = Mission(
        mission_id=mission_data["missionId"],
        user_id=mission_data["user_id"],
        career=mission_data["career"],
        journey=mission_data["journey"],
        age=mission_data["age"],
        level=mission_data["level"],
        xp=mission_data["xp"],
        status=mission_data["status"],
        created_at=mission_data["createdAt"],
        mission_json=json.dumps(mission_data)
    )

    db.add(mission)

    db.commit()

    db.refresh(mission)

    return mission


def get_mission(
    db: Session,
    mission_id: str
):

    return (
        db.query(Mission)
        .filter(
            Mission.mission_id == mission_id
        )
        .first()
    )


def get_user_missions(
    db: Session,
    user_id: int
):

    return (
        db.query(Mission)
        .filter(
            Mission.user_id == user_id
        )
        .all()
    )