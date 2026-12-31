# Task API — From Code to Green CI
Course FastAPI starter with DevOps tests, Ruff, Docker, Compose and GitHub Actions.

## Prerequisites
Git, Python 3.11+, Ubuntu/WSL2 or Linux, curl, Docker Engine/Desktop with Compose v2.

## Clean clone and local execution
Clone the repository using its GitHub clone URL; run all commands in the repository root.
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
unset DATABASE_URL
python -m ruff check .
python -m pytest -v
python -m uvicorn app.main:app --reload
```
Visit http://127.0.0.1:8000/docs and http://127.0.0.1:8000/health.
SQLite data is stored in data/tasks.db. Stop the server before using Docker.

## Docker
```bash
docker build -t task-api:local .
docker run -d --name task-api-local -p 8000:8000 task-api:local
curl -i http://127.0.0.1:8000/health
docker logs task-api-local
docker rm -f task-api-local
```
Wait for startup before sending the health request.

## Compose and PostgreSQL
```bash
cp .env.example .env
# Edit .env: use the same local URL-safe password in POSTGRES_PASSWORD and DATABASE_URL.
docker compose up -d --build
docker compose ps
curl -i -X POST http://127.0.0.1:8000/tasks -H 'Content-Type: application/json' -d '{"title":"Persist me"}'
curl -i http://127.0.0.1:8000/tasks
docker compose down
docker compose up -d
curl -i http://127.0.0.1:8000/tasks
```
Wait until the API starts before curl. Record the exact task ID before and after restart;
the named volume preserves it. Never use down -v during this experiment. The DB hostname
inside the API container is db, not localhost. /health only measures API liveness.

## API contract
See docs/API_SPEC.md and interactive /docs. POST creates a todo task; PATCH changes status;
DELETE returns 204 on success; invalid input returns 422 and missing IDs return 404.

## CI and review
The workflow runs on pull requests to main and pushes to main. It installs dependencies,
runs Ruff and pytest, then builds a Docker image. The author must not approve or merge
their own PR. Only merge after a peer review and green CI.

## Troubleshooting
- Import error: activate the venv, install requirements-dev.txt, run from project root.
- SQLite error: ensure data/ exists and DATABASE_URL is unset.
- Port occupied: stop previous app/container before starting another.
- Docker build failure: inspect COPY requirements.txt order.
- Container exits: docker ps -a and docker logs.
- DB error: docker compose ps and docker compose logs api db; check hostname, credentials, readiness.
- Data missing: check named volume and never run down -v unless intentional.
- CI not triggered: open a PR against main and check the Actions tab.

See docs/ENGINEERING_DECISIONS.md and evidence/MIDTERM_EVIDENCE.md.
