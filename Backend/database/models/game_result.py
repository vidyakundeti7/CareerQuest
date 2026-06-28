from sqlalchemy import Column, Integer, String

from database.db import Base


class GameResult(Base):

    __tablename__ = "game_results"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    user_id = Column(
        Integer,
        nullable=False
    )

    mission_title = Column(
        String
    )

    score = Column(
        Integer
    )

    xp_earned = Column(
        Integer
    )

    feedback = Column(
        String
    )

    completed = Column(
        String
    )

    completed_at = Column(
        String
    )