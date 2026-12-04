# Reproduction Guide

Author: Tariq Hussain

## Prerequisites

Ubuntu 24.04, Python 3.12, Git, curl, jq, SQLite
and Docker Engine with BuildKit support.

## Local installation

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements-dev.txt
    flask --app wsgi init-db
    flask --app wsgi seed-db
    flask --app wsgi seed-db

A fresh database seeds five records.
The second seed creates zero additional records.

## Development server

    flask --app wsgi run --host 127.0.0.1 --port 5000

From another terminal:

    curl -fsS http://127.0.0.1:5000/api/health | jq
    curl -fsS http://127.0.0.1:5000/api/items | jq
    curl -fsS http://127.0.0.1:5000/report

Stop the development server with Ctrl+C.

## Automated testing

    pytest --cov=app --cov-report=term-missing -q

## Gunicorn

    gunicorn --check-config -c gunicorn.conf.py wsgi:app
    GUNICORN_WORKERS=3 gunicorn -c gunicorn.conf.py wsgi:app

Stop the host Gunicorn server before troubleshooting
conflicting port mappings.

## Hardened Docker deployment

Use an unused container name and port.

    docker build -t inventory-api:1.1.0-hardened .
    docker volume create inventory-data
    export SECRET_KEY=$(python3 -c 'import secrets; print(secrets.token_hex(32))')

    docker run -d --name inventory -p 127.0.0.1:8080:8000 -e APP_VERSION=1.0.1 -e SECRET_KEY --read-only --tmpfs /tmp:rw,noexec,nosuid,size=64m --cap-drop ALL --security-opt no-new-privileges:true -v inventory-data:/app/instance --restart unless-stopped inventory-api:1.1.0-hardened

    unset SECRET_KEY

Wait until the container is healthy.

    docker exec inventory flask --app wsgi seed-db
    docker inspect --format '{{.State.Health.Status}}' inventory
    curl -fsS http://127.0.0.1:8080/api/health | jq

A fresh volume contains five seeded records.
The sixth archived record was added during persistence testing.

## Baseline release

    git worktree add --detach ../inventory-baseline v1.0.0

The baseline preserves 11 tests and the original Dockerfile.

## Portfolio reproduction

    python3 -m venv .portfolio-venv
    .portfolio-venv/bin/python -m pip install -r requirements-portfolio.txt
    .portfolio-venv/bin/python tools/generate_portfolio.py

## Cleanup

    docker stop inventory
    docker rm inventory

Keep inventory-data if the database is still needed.
Removing the volume permanently deletes its stored data.

The base image tag and transitive dependencies may change.
Future image sizes are not guaranteed to be identical.
