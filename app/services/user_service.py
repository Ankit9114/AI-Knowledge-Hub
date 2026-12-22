
from sqlalchemy.orm import Session

from app.models.user import User


def create_user(db: Session, user_data: dict):

    user = User(**user_data)

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def get_all_users(db: Session):

    return db.query(User).all()


def get_user_by_id(db: Session, user_id: int):

    return db.query(User).filter(
        User.id == user_id
    ).first()


def get_user_by_email(db: Session, email: str):

    return db.query(User).filter(
        User.email == email
    ).first()


def update_user(db: Session, user_id: int, user_data: dict):

    user = get_user_by_id(db, user_id)

    if not user:
        return None

    for key, value in user_data.items():
        setattr(user, key, value)

    db.commit()
    db.refresh(user)

    return user


def delete_user(db: Session, user_id: int):

    user = get_user_by_id(db, user_id)

    if not user:
        return False

    db.delete(user)
    db.commit()

    return True
