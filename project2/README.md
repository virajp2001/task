# Task Manager API

A complete FastAPI backend for creating and managing tasks.

## Setup

```bash
cd project2
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` for Swagger UI.

## API

- `GET /health`
- `GET /api/v1/tasks?completed=false&limit=100&offset=0`
- `POST /api/v1/tasks`
- `GET /api/v1/tasks/{task_id}`
- `PATCH /api/v1/tasks/{task_id}`
- `DELETE /api/v1/tasks/{task_id}`

Example:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Plan launch","description":"Review priorities"}'
```

## Tests

```bash
pytest
```
