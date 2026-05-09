from sqlalchemy.orm import Session

from models import User
from schemas import UserCreate
from services.auth import get_password_hash


def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()


def create_user(db: Session, user: UserCreate):
    db_user = User(
        username=user.username,
        email=user.email,
        password=get_password_hash(user.password),
        confirmed=False,
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


def confirm_email(db: Session, email: str):
    user = get_user_by_email(db, email)

    if user is None:
        return None

    user.confirmed = True
    db.commit()
    db.refresh(user)

    return user


def update_avatar(db: Session, user: User, avatar_url: str):
    user.avatar = avatar_url
    db.commit()
    db.refresh(user)

    return user