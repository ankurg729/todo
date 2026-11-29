# Backend Task Breakdown

This plan is based on the current project structure and the conventions in `AGENTS.md`. The listed application and test files are expected to be created or modified during a later implementation phase. This document does not authorize or include application code changes.

## Tasks

### SETUP-01 — Define Task contract and persistence foundation

- **What:** Confirm the minimal Task fields and PUT semantics described in `FEATURES.md`; add SQLAlchemy Task model, SQLite engine/session configuration, and a simple table-creation mechanism suitable for this beginner project. Keep the database URL configurable enough for tests to use a temporary SQLite database.
- **Expected files:** Create `src/task_manager/database.py`, `src/task_manager/models.py`; modify `src/task_manager/main.py` only if startup table creation is required; create `tests/conftest.py` for isolated test database setup; modify `docs/FEATURES.md` only if the proposed contract is changed.
- **Dependencies:** None. This is the foundation for all five endpoints.
- **Acceptance criteria:** The Task table represents the agreed fields; application code can obtain a database session; tests can initialize and clean up an isolated database; no endpoint CRUD behavior is introduced in this task.
- **Unit testing requirements:** Verify table/session setup against a temporary SQLite database and ensure test database state is isolated between tests.
- **Independent/parallel:** Can be developed independently first; it is a prerequisite to every feature task. See parallelization note below for doing it alongside `SETUP-02`.

### SETUP-02 — Define Task request and response schemas

- **What:** Add Pydantic models for task creation, update, and responses. Validate the required title and establish defaults and response serialization for the agreed contract.
- **Expected files:** Create `src/task_manager/schemas.py`; create `tests/test_schemas.py`.
- **Dependencies:** Contract in `docs/FEATURES.md`; no code dependency on `SETUP-01` if field names and types are agreed first.
- **Acceptance criteria:** Create and update payloads validate the agreed fields; invalid titles are rejected; response schema includes the server-generated ID and task fields; public schema behavior is type annotated/documented where useful.
- **Unit testing requirements:** Test valid inputs, missing/blank title behavior, defaults, and response serialization.
- **Independent/parallel:** Yes. Can run in parallel with `SETUP-01` because the files do not overlap, provided both follow the agreed contract. It must finish before endpoint tasks.

### TASK-01 — Create Task

- **What:** Implement `POST /tasks`, validate the request, persist it through the configured session, and return the created task.
- **Expected files:** Modify `src/task_manager/main.py`; create `tests/test_create_task.py`.
- **Dependencies:** `SETUP-01`, `SETUP-02`.
- **Acceptance criteria:** Valid input creates one persisted task; response is HTTP 201 and contains the generated ID and agreed fields; invalid input returns FastAPI/Pydantic validation response; no task is persisted for invalid input.
- **Unit testing requirements:** Test successful creation and response shape, persistence, missing required title, and blank/invalid title.
- **Independent/parallel:** Can run after setup tasks. Implement sequentially with other endpoint tasks because `main.py` is shared under current project conventions.

### TASK-02 — Get All Tasks

- **What:** Implement `GET /tasks` and serialize persisted tasks as a collection.
- **Expected files:** Modify `src/task_manager/main.py`; create `tests/test_get_all_tasks.py`.
- **Dependencies:** `SETUP-01`, `SETUP-02`.
- **Acceptance criteria:** Returns HTTP 200 and a JSON list; returns an empty list when the database has no tasks; returns all existing tasks with the agreed response fields.
- **Unit testing requirements:** Test empty database response, multiple persisted tasks, and response field shape.
- **Independent/parallel:** Can run after setup tasks. Do not implement concurrently with other route tasks while all routes are in `main.py`.

### TASK-03 — Get Task By ID

- **What:** Implement `GET /tasks/{task_id}` to retrieve one persisted task.
- **Expected files:** Modify `src/task_manager/main.py`; create `tests/test_get_task_by_id.py`.
- **Dependencies:** `SETUP-01`, `SETUP-02`.
- **Acceptance criteria:** Existing ID returns HTTP 200 and the task; unknown ID returns HTTP 404 with a consistent error response.
- **Unit testing requirements:** Test retrieval and response shape for an existing task, plus not-found behavior.
- **Independent/parallel:** Can run after setup tasks. Do not implement concurrently with other route tasks while all routes are in `main.py`.

### TASK-04 — Update Task

- **What:** Implement `PUT /tasks/{task_id}` with the full-replacement semantics specified in `FEATURES.md`; persist the updated fields and return the updated task.
- **Expected files:** Modify `src/task_manager/main.py`; create `tests/test_update_task.py`.
- **Dependencies:** `SETUP-01`, `SETUP-02`, `TASK-01` (reuses the agreed task fields and stored-task lifecycle).
- **Acceptance criteria:** Existing task is fully replaced for supported writable fields and returned with HTTP 200; unknown ID returns HTTP 404; invalid request does not change stored data.
- **Unit testing requirements:** Test field updates and persisted result, missing ID, invalid payload, and no mutation on validation failure.
- **Independent/parallel:** Can run after setup tasks; schedule after create behavior is agreed. Do not implement concurrently with other route tasks while all routes are in `main.py`.

### TASK-05 — Delete Task

- **What:** Implement `DELETE /tasks/{task_id}` and define one consistent success response (recommended: HTTP 204 with no response body).
- **Expected files:** Modify `src/task_manager/main.py`; create `tests/test_delete_task.py`.
- **Dependencies:** `SETUP-01`; may follow `TASK-01` so deletion can be exercised against a created task.
- **Acceptance criteria:** Existing task is removed and returns HTTP 204 with no body; subsequent retrieval/listing confirms it is absent; unknown ID returns HTTP 404.
- **Unit testing requirements:** Test successful deletion and absence afterward, 204 response shape, and not-found behavior.
- **Independent/parallel:** Can run after setup tasks. Do not implement concurrently with other route tasks while all routes are in `main.py`.

## Execution order

Recommended order:

1. Review and confirm the proposed Task fields and PUT behavior in `FEATURES.md`.
2. Complete `SETUP-01` and `SETUP-02` in parallel, then review that both implement the same contract.
3. Implement and review `TASK-01` (Create Task).
4. Implement and review `TASK-02` (Get All Tasks), then `TASK-03` (Get Task By ID).
5. Implement and review `TASK-04` (Update Task), then `TASK-05` (Delete Task).

The five endpoint tasks all modify `src/task_manager/main.py` under the current `AGENTS.md` rule, so they should be handled one at a time unless a later approved change first establishes separate route modules. Tests can be written alongside their corresponding endpoint tasks.

## Parallel tasks

The two tasks that can potentially run in parallel are **SETUP-01 — Define Task contract and persistence foundation** and **SETUP-02 — Define Task request and response schemas**. They work in separate files and depend only on a shared, agreed API contract. Review their field names and types together before starting endpoint work.
