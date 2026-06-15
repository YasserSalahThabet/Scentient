"""Database engine and session configuration."""

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.config import settings

engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {},
    echo=settings.DEBUG,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    """FastAPI dependency that yields a database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Create all tables. Call on startup."""
    import app.models.user  # noqa: F401
    import app.models.quiz  # noqa: F401
    import app.models.blend  # noqa: F401
    import app.models.order  # noqa: F401
    import app.models.device  # noqa: F401
    import app.models.subscription  # noqa: F401
    Base.metadata.create_all(bind=engine)
