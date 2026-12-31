# Engineering decisions

## Git / review
Goal: protect main. Choice: separate author and reviewer, feature branches and separate commits for failure/fix. Reason: feedback and an auditable quality gate. Risk: self-merge compromises independent review. Verification: real GitHub PR, review, green CI and merger records. Best practice: never rewrite experimental history or merge red CI.

## Testing
Goal: detect contract regressions. Choice: preserve smoke tests and isolated in-memory SQLite fixture; add creation, title validation, update, missing ID, invalid status and deletion tests. Reason: verify API behavior without production data. Risk: shared state may cause unreliable tests. Verification: pytest and F1 regression experiment. Best practice: test status codes and response body, and keep fixtures isolated.

## CI
Goal: consistent quality checks. Choice: pull_request and push to main, Python 3.11, install dependencies, Ruff, pytest, Docker build. Reason: checks run against proposed and merged changes. Risk: green build alone does not guarantee runtime success. Verification: Actions run URLs and red/green F1/F2. Best practice: limited permissions and no secrets in logs.

## Dockerfile
Goal: reproducible API container. Choice: python:3.11-slim, copy requirements before pip install, then app code, create SQLite data directory, Uvicorn on 0.0.0.0:8000. Reason: cache dependency layers across code changes; SQLite needs parent directory. Risk: wrong COPY ordering fails build, wrong module fails runtime. Verification: build, run, health request and F2/F3. Best practice: .dockerignore and no secrets in image.

## Compose
Goal: orchestrate API and database. Choice: separate services with pg_isready healthcheck and service_healthy dependency. Reason: API needs available DB at startup. Risk: bad service name or credentials. Verification: compose ps and F4 logs plus POST/GET. Best practice: avoid unnecessary host exposure of DB.

## PostgreSQL
Goal: relational persistence independent of API. Choice: official postgres:16, psycopg connection URL from untracked .env, db hostname. Reason: Compose service DNS resolves db; localhost points to the API itself. Risk: authentication or host mismatch. Verification: POST/GET, not just /health. Best practice: use matching local environment values and do not commit secrets.

## Volume
Goal: persistent tasks across container recreation. Choice: named volume task_db_data at /var/lib/postgresql/data. Reason: container removal does not remove named volumes. Risk: down -v deletes data. Verification: record task ID before down and after up. Best practice: protect volume, use controlled backup and deletion.
