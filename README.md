# Task Manager API

A beginner-friendly REST API project built with FastAPI. The current setup includes a health check only; task management endpoints have not been added.

## Requirements

- Python 3.11 or newer
- [uv](https://docs.astral.sh/uv/)

## Set up

From the project root, sync dependencies and create the virtual environment:

```powershell
uv sync
```

This installs the runtime and development dependencies into `.venv` and creates or updates `uv.lock`.

## Run the API

```powershell
uv run uvicorn task_manager.main:app --reload
```

The API is available at `http://127.0.0.1:8000`. Interactive API documentation is at `http://127.0.0.1:8000/docs`.

## Run tests

```powershell
uv run pytest
```

The initial test checks that `GET /health` returns HTTP 200 and `{"status": "ok"}`.
