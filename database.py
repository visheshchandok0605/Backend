# database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

SQLALCHEMY_DATABASE_URL = "sqlite:///./inventory.db"

# `check_same_thread=False` is required only for SQLite when using it with FastAPI
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """
    Provide a new SQLAlchemy database session for a request and
    ensure it is closed after the request is handled.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()