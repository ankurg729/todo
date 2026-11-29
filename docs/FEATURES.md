# Task Manager API Features

## Project context

The project currently contains a FastAPI application with `GET /health`, a `src/task_manager/` package, `tests/`, and `uv` project configuration. The repository rules in `AGENTS.md` call for a simple beginner-friendly design, type hints on public functions and API handlers, tests under `tests/`, and `uv` for dependency management. They also say to keep routes and app startup in `src/task_manager/main.py` until growth justifies splitting them.

The five requested features are the standard Task CRUD operations. They should share one persisted Task resource and a consistent API contract. No task fields or validation rules were specified, so the first implementation task must settle a minimal contract and document it before endpoint behavior is added. A reasonable initial contract is `id` (server-generated integer), `title` (required non-empty string), `description` (optional string), and `completed` (boolean defaulting to false). Changes to this proposal should be made before implementation begins.

## Feature list

1. **Create Task** — `POST /tasks` validates a task payload, persists a new task, and returns the created task with its generated ID.
2. **Get All Tasks** — `GET /tasks` returns all persisted tasks as a collection, including an empty collection when none exist.
3. **Get Task By ID** — `GET /tasks/{task_id}` returns one task or a clear `404 Not Found` response when the ID does not exist.
4. **Update Task** — `PUT /tasks/{task_id}` updates the supported task fields, persists the result, and returns `404 Not Found` for a missing task. The implementation plan assumes full replacement semantics for PUT; partial updates can be added later if requested.
5. **Delete Task** — `DELETE /tasks/{task_id}` removes the task and returns a documented success response; a missing ID returns `404 Not Found`.

## Shared behavior

- Use SQLite through SQLAlchemy for persistence; do not store task state in process memory.
- Use Pydantic request/response models to define and validate the API contract.
- Return JSON responses with consistent field names and appropriate HTTP status codes.
- Cover successful behavior, invalid input where relevant, empty results, and missing IDs with tests.
- Keep implementation straightforward. Avoid repository/service layers or other abstractions unless the codebase grows enough to need them.
