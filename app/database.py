"""
Database connection and session configuration for AI Career Guidance System.
Uses SQLite and SQLAlchemy ORM.
"""

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Database file location
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "career_guidance.db")
DATABASE_URL = f"sqlite:///{DB_PATH}"

# Engine with check_same_thread=False for SQLite concurrency
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    echo=False
)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base model
Base = declarative_base()


def get_db():
    """Dependency that provides a database session and closes it on completion."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
