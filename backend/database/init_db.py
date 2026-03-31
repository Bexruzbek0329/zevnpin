from backend.database.session import Base, engine
from backend.models import order, user  # noqa: F401


def init_db() -> None:
    """Create SQLite tables on startup."""
    Base.metadata.create_all(bind=engine)
