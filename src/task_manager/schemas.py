"""Pydantic request and response models for tasks."""

from pydantic import BaseModel, ConfigDict, field_validator


class TaskCreate(BaseModel):
    """Fields accepted when creating a task."""

    model_config = ConfigDict(extra="forbid")

    title: str
    description: str | None = None
    completed: bool = False

    @field_validator("title")
    @classmethod
    def title_must_not_be_blank(cls, value: str) -> str:
        """Reject empty or whitespace-only titles without rewriting them."""
        if not value.strip():
            raise ValueError("title must contain at least one non-whitespace character")
        return value


class TaskUpdate(BaseModel):
    """Writable fields for a full task replacement (HTTP PUT)."""

    model_config = ConfigDict(extra="forbid")

    title: str
    description: str | None = None
    completed: bool = False

    @field_validator("title")
    @classmethod
    def title_must_not_be_blank(cls, value: str) -> str:
        """Reject empty or whitespace-only titles without rewriting them."""
        if not value.strip():
            raise ValueError("title must contain at least one non-whitespace character")
        return value


class TaskResponse(BaseModel):
    """Task fields returned by the API, including the generated ID."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str | None
    completed: bool
