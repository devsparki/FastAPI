# Advanced FastAPI Issue Tracker (JWT, RBAC, Async SQLAlchemy, Redis Cache, Celery, Docker)

A production-grade sample project demonstrating:
- **FastAPI** with async SQLAlchemy + Pydantic v2
- **JWT authentication** with refresh tokens
- **Role-Based Access Control (RBAC)**
- **Redis caching** (optional) for hot endpoints
- **Celery** background jobs (email notifications + periodic cleanups)
- **Docker & docker-compose** to run API + Redis + Celery worker + Flower
- **pytest** with an async test client and temporary SQLite database
- **Config via env vars** with `.env` support

> Default DB is SQLite for local dev; you can switch to Postgres by editing `DATABASE_URL`.

## Quickstart (Dev)

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Go to http://localhost:8000/docs

## Docker (API + Redis + Celery + Flower)

```bash
cp .env.example .env
docker compose up --build
```

- API: http://localhost:8000
- Docs: http://localhost:8000/docs
- Flower (Celery monitoring): http://localhost:5555

## Test

```bash
pytest -q
```

## Features

- **Users**: signup/login, refresh tokens, roles (`admin`, `manager`, `reporter`)
- **Projects**: create/list
- **Issues**: CRUD, assignment, status transitions
- **Caching**: list issues endpoint caches hot results (if Redis is available)
- **Background tasks**: email notification on new issue (Celery), periodic cleanup
- **Clean architecture**: routers/CRUD/services separation

## Notes

- This project targets Python 3.11+.
- Swap SQLite → Postgres by setting `DATABASE_URL` in `.env`.
- In CI, you can run `pytest` headless; tests use an in-memory SQLite DB.
