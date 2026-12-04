# System Architecture

Author: Tariq Hussain

![Architecture](../portfolio/architecture/01-system-architecture.png)

## Application components

- wsgi.py: WSGI entry point.
- config.py: Environment-driven configuration.
- app/__init__.py: Application factory and error handlers.
- app/extensions.py: SQLAlchemy extension.
- app/models.py: Inventory data model.
- app/routes.py: REST API and validation.
- app/views.py: HTML reporting.
- app/commands.py: Database management CLI.
- app/templates/: Jinja2 templates.

## Inventory model

| Field | Type | Constraint |
|---|---|---|
| id | Integer | Primary key |
| name | String(80) | Required and unique |
| category | String(40) | Default general |
| quantity | Integer | Non-negative API validation |
| location | String(80) | Default unassigned |
| created_at | DateTime | UTC timestamp |

## Database isolation

Host database: five records and 157 units.
Test database: isolated in-memory SQLite.
Container database: six records and 163 units.

The inventory-data named volume is mounted at /app/instance.

## Configuration

| Variable | Purpose |
|---|---|
| SECRET_KEY | Application secret |
| DATABASE_URL | SQLAlchemy database URI |
| LOW_STOCK_THRESHOLD | Default five |
| APP_VERSION | Application version |
| LOG_LEVEL | Application logging |
| GUNICORN_BIND | Listening address |
| GUNICORN_WORKERS | Worker count |
| GUNICORN_ACCESS_LOG | Access logging |
| GUNICORN_ERROR_LOG | Error logging |
| GUNICORN_LOG_LEVEL | Gunicorn logging |

![Factory](../portfolio/architecture/02-application-factory.png)
