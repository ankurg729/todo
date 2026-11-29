from types import SimpleNamespace

import pytest
from pydantic import ValidationError

from task_manager.schemas import TaskCreate, TaskResponse, TaskUpdate


def test_create_schema_defaults_optional_fields() -> None:
    task = TaskCreate(title="Read a book")

    assert task.model_dump() == {
        "title": "Read a book",
        "description": None,
        "completed": False,
    }


def test_create_schema_accepts_null_description_and_explicit_completed() -> None:
    task = TaskCreate(title="Read a book", description=None, completed=True)

    assert task.description is None
    assert task.completed is True


@pytest.mark.parametrize("title", ["", " ", "\t\n"])
def test_create_schema_rejects_blank_title(title: str) -> None:
    with pytest.raises(ValidationError):
        TaskCreate(title=title)


def test_create_schema_preserves_nonblank_title_text() -> None:
    task = TaskCreate(title="  Read a book  ")

    assert task.title == "  Read a book  "


def test_update_schema_requires_title_and_defaults_replaced_fields() -> None:
    task = TaskUpdate(title="Updated task")

    assert task.model_dump() == {
        "title": "Updated task",
        "description": None,
        "completed": False,
    }


def test_update_schema_rejects_blank_title() -> None:
    with pytest.raises(ValidationError):
        TaskUpdate(title="   ")


@pytest.mark.parametrize("schema", [TaskCreate, TaskUpdate])
def test_request_schemas_reject_generated_id(schema: type[TaskCreate] | type[TaskUpdate]) -> None:
    with pytest.raises(ValidationError):
        schema.model_validate({"id": 42, "title": "A task"})


def test_response_schema_reads_attributes_from_model_like_object() -> None:
    model_like_object = SimpleNamespace(
        id=7,
        title="Persisted task",
        description=None,
        completed=False,
    )

    response = TaskResponse.model_validate(model_like_object)

    assert response.model_dump() == {
        "id": 7,
        "title": "Persisted task",
        "description": None,
        "completed": False,
    }
