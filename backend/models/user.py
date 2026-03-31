from sqlalchemy import Column, Float, Integer
from sqlalchemy.orm import relationship

from backend.database.session import Base


class User(Base):
    """Application user linked by Telegram ID."""

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    telegram_id = Column(Integer, unique=True, nullable=False, index=True)
    balance = Column(Float, nullable=False, default=0.0)

    orders = relationship("Order", back_populates="user", cascade="all, delete-orphan")
