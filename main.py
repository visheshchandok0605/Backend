# main.py
from fastapi import FastAPI

from database import Base, engine
import models
from routes import router as api_router


def create_database() -> None:
    """
    Create all database tables if they do not already exist.

    This uses SQLAlchemy's metadata to generate the SQLite schema.
    """
    # Import models so they are registered with SQLAlchemy's Base metadata
    models  # noqa: F401  # Ensure models are imported
    Base.metadata.create_all(bind=engine)


def create_app() -> FastAPI:
    """
    Create and configure a FastAPI application instance.
    """
    app = FastAPI(
        title="QuickCart Product Inventory API",
        description="A simple product inventory API built with FastAPI and SQLite.",
        version="1.0.0",
    )

    # Include the main API router
    app.include_router(api_router)

    return app


# Initialize database and app
create_database()
app = create_app()