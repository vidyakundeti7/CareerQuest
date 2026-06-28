from sqlalchemy import Column, Integer, String

from database.db import Base


class User(Base):
    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String,
        unique=True,
        nullable=False
    )

    age = Column(
        Integer,
        nullable=False
    )

    xp = Column(
        Integer,
        default=0
    )

    level = Column(
        Integer,
        default=1
    )

    missions = Column(
        Integer,
        default=0
    )

    streak = Column(
        Integer,
        default=1
    )

    badge = Column(
        String,
        default="Career Explorer"
    )

    current_career = Column(
        String,
        nullable=True
    )

    last_active_date = Column(
        String
    )

    created_at = Column(
        String
    )