from ..model.users.users import Users
from sqlalchemy.orm import Session


def create_user(db: Session, user_data: dict) -> Users:
    user = Users(**user_data)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
