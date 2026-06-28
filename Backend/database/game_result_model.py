from sqlalchemy.orm import Session

from database.models.game_result import GameResult


def create_game_result(
    db: Session,
    data: dict
):

    result = GameResult(**data)

    db.add(result)

    db.commit()

    db.refresh(result)

    return result


def get_user_results(
    db: Session,
    user_id: int
):

    return (
        db.query(GameResult)
        .filter(
            GameResult.user_id == user_id
        )
        .all()
    )