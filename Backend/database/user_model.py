from sqlalchemy.orm import Session

from database.models.user import User


def create_user(db: Session, user_data: dict):

    user = User(**user_data)

    db.add(user)

    db.commit()

    db.refresh(user)

    return user


def get_user(db: Session, user_id: int):

    return (
        db.query(User)
        .filter(User.id == user_id)
        .first()
    )


def get_user_by_name(db: Session, name: str):

    return (
        db.query(User)
        .filter(User.name == name)
        .first()
    )


def get_all_users(db: Session):

    return db.query(User).all()


def update_user(db: Session, user_id: int, data: dict):

    user = get_user(db, user_id)

    if not user:
        return None

    for key, value in data.items():
        setattr(user, key, value)

    db.commit()

    db.refresh(user)

    return user


def delete_user(db: Session, user_id: int):

    user = get_user(db, user_id)

    if not user:
        return False

    db.delete(user)

    db.commit()

    return True