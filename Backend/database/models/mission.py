from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text

from database.db import Base


class Mission(Base):

    __tablename__ = "missions"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    mission_id = Column(
        String,
        unique=True,
        nullable=False
    )

    user_id = Column(
        Integer,
        nullable=False
    )

    career = Column(
        String,
        nullable=False
    )

    journey = Column(
        String,
        nullable=False
    )

    age = Column(
        Integer,
        nullable=False
    )

    level = Column(
        Integer,
        nullable=False
    )

    xp = Column(
        Integer,
        default=0
    )

    status = Column(
        String,
        default="Pending"
    )

    created_at = Column(
        String
    )

    # ⭐ Entire Gemini response stored here
    mission_json = Column(
        Text,
        nullable=False
    )