# AI Life OS — Backend (MVP)

FastAPI + SQLAlchemy backend. Runs on SQLite by default (zero setup); switch
`DATABASE_URL` in `.env` to Postgres for production (docker-compose provided).

## Run locally (SQLite, fastest)
```
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```
Open http://localhost:8000/docs for interactive Swagger UI.

## Run with Docker (Postgres)
```
docker compose up --build
```

## Endpoints (all under /api/v1)
- POST /auth/register, /auth/login, /auth/refresh, GET /auth/me
- CRUD /tasks (filter by status/category/priority/search, pagination)
- CRUD /notes
- CRUD /reminders
- GET /dashboard/summary

Auth: send `Authorization: Bearer <access_token>` on protected routes.
