# Project rules

- Keep the architecture simple and suitable for beginners.
- Use Python type hints for public functions and API handlers.
- Keep HTTP routes and app startup in `src/task_manager/main.py` until growth justifies splitting them.
- Put automated tests in `tests/` and name test files `test_*.py`.
- Use `uv` for dependency and virtual environment management; update `uv.lock` when dependencies change.
- Do not add Task CRUD behavior until it is explicitly requested.
- Prefer small, readable changes and explain non-obvious choices.
