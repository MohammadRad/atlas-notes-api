# Atlas Notes API

A portfolio REST API for personal notes and tags built with FastAPI and SQLAlchemy.
It focuses on clean code, tests, and practical features you'd expect in a junior–mid backend role:
auth, pagination, filtering, and a few thoughtful details.

## Why this exists
This example explores:
- Account system with JWT, password hashing, and simple permissions
- CRUD for a real entity (notes) with tags, search, and pagination
- Example integration tests and a CI workflow
- Docker setup for local development

## Quick start
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -U pip && pip install -r requirements.txt
cp .env.example .env
alembic upgrade head
uvicorn app.main:app --reload
```

### With Docker
```bash
cp .env.example .env
docker compose up --build
```
API: http://localhost:8000 (Swagger at `/docs`).

## API highlights
- `POST /api/v1/auth/register`, `POST /api/v1/auth/login`
- `GET /api/v1/users/me`
- `POST /api/v1/notes` create a note (title, content, tags[])
- `GET /api/v1/notes?search=&tag=&limit=10&offset=0` list with filters
- `PATCH /api/v1/notes/{id}` update title/content/tags
- `DELETE /api/v1/notes/{id}` soft-delete (kept for audit), `GET /api/v1/notes/{id}`

## Tests & lint
```bash
pytest -q
pre-commit install
pre-commit run --all-files
```

## Project structure
```
app/
  api/v1/endpoints/   # auth, users, notes
  core/               # config, logging
  db/                 # session
  models/             # user, note, note_tag
  schemas/            # pydantic models
  services/           # domain services (notes.py)
  main.py
alembic/              # migrations
```

## Possible next steps
- Shareable notes (permissions per note)
- Async SQLAlchemy engine
- Rate limiting and request ID
- OpenAPI examples + JSON:API-like pagination

## Development status

Source files are now available directly in the repository; the original ZIP is retained for reference. This is a local-development portfolio project, not a production-ready service. Replace the example JWT secret and configure the database before running. The integration suite, token separation, request validation, and deployment configuration require additional verification before deployment.
