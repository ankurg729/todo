"""SQLite engine and database session helpers."""

import os
from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker


DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./tasks.db")

# SQLite connections are commonly used by FastAPI from more than one thread
# during a request, so disable its default same-thread connection check.
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Base(DeclarativeBase):
    """Base class shared by SQLAlchemy models."""


def create_tables(database_engine: Engine = engine) -> None:
    """Create all tables registered with the declarative base."""
    Base.metadata.create_all(bind=database_engine)


def get_db() -> Generator[Session, None, None]:
    """Yield a database session and close it after the caller is done."""
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
