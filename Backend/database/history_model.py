from sqlalchemy.orm import Session

from database.models.game_result import GameResult


def get_user_history(
    db: Session,
    user_id: int
):

    return (
        db.query(GameResult)
        .filter(
            GameResult.user_id == user_id
        )
        .order_by(
            GameResult.id.desc()
        )
        .all()
    )