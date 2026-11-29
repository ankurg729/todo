from sqlalchemy import inspect

from task_manager.models import Task


def test_database_tables_are_created(test_engine) -> None:
    inspector = inspect(test_engine)

    assert "tasks" in inspector.get_table_names()


def test_task_fields_persist_with_contract_defaults(db_session) -> None:
    task = Task(title="Read a book")
    db_session.add(task)
    db_session.commit()
    db_session.refresh(task)

    assert isinstance(task.id, int)
    assert task.title == "Read a book"
    assert task.description is None
    assert task.completed is False


def test_database_starts_empty_for_each_test(db_session) -> None:
    assert db_session.query(Task).count() == 0


def test_task_can_be_persisted_in_test_database(db_session) -> None:
    db_session.add(Task(title="Temporary task"))
    db_session.commit()

    assert db_session.query(Task).count() == 1
