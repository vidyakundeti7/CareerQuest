from sqlalchemy.orm import Session

from database.models.user import User


def get_leaderboard(db: Session):

    return (
        db.query(User)
        .order_by(
            User.xp.desc(),
            User.missions.desc()
        )
        .all()
    )