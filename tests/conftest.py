"""Shared fixtures for isolated database tests."""

from collections.abc import Generator

import pytest
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session

from task_manager.database import Base
from task_manager import models  # noqa: F401 - registers Task with Base metadata.


@pytest.fixture
def test_engine(tmp_path) -> Generator[Engine, None, None]:
    """Create a fresh SQLite database for one test."""
    database_file = tmp_path / "test.db"
    engine = create_engine(f"sqlite:///{database_file}")
    Base.metadata.create_all(bind=engine)
    try:
        yield engine
    finally:
        engine.dispose()


@pytest.fixture
def db_session(test_engine: Engine) -> Generator[Session, None, None]:
    """Provide a session connected to the test's temporary database."""
    with Session(test_engine) as session:
        yield session
