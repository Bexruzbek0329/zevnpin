from sqlalchemy.orm import Session

from backend.models.user import User


def get_or_create_user(db: Session, telegram_id: int) -> User:
    """Find the user by Telegram ID or create a new record."""
    user = db.query(User).filter(User.telegram_id == telegram_id).first()
    if user:
        return user

    user = User(telegram_id=telegram_id, balance=0.0)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
