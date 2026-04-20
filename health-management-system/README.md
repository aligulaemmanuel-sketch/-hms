# Health Management System

This repository contains a full-stack health management application.

- `frontend/` - Next.js 14 app with app router and basic dashboard pages
- `backend/` - FastAPI backend with auth, patient, appointment, and AI route scaffolding
- `docker-compose.yml` - Container orchestration for frontend and backend

## Start locally

From the root:

```bash
cd health-management-system
cd backend && pip install -r requirements.txt
cd ../frontend && npm install
```

### Initialize the database

Make sure your database is running and the backend `.env` is configured.

```bash
cd health-management-system/backend
python create_db.py
```

## Run with Docker

The Docker Compose setup includes a PostgreSQL database and passes the connection string to the backend as `DATABASE_URL`.

```bash
docker compose up --build
```
