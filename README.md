# TaskBoard
Built while learning GitHub.
A tiny task-tracking API built with Flask. It is the practice project for learning every GitHub feature, one phase at a time.

## Run it

    python -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements-dev.txt
    flask --app app run --debug

## Test it

    python -m pytest -q

## API

| Method | Path | What it does |
|---|---|---|
| GET | /health | Health check |
| GET | /tasks | List tasks (`?done=true` or `?done=false` to filter) |
| POST | /tasks | Create a task. Body: `{"title": "..."}` |
| GET | /tasks/<id> | Get one task |
| PATCH | /tasks/<id> | Update `title` and/or `done` |
| DELETE | /tasks/<id> | Delete a task |
