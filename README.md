# RESTful Flask Inventory API

## Building, Testing and Containerizing a RESTful Flask Application from the Terminal

**Author:** Tariq Hussain  
**Lab ID:** 64_Python_Flask_I  
**Environment:** Ubuntu 24.04 LTS  
**Completion date:** December 4, 2026  
**Technical acceptance:** PASS

![Tasks](https://img.shields.io/badge/Tasks-8%2F8-success)
![Challenges](https://img.shields.io/badge/Challenges-3%2F3-success)
![Tests](https://img.shields.io/badge/Tests-18%2F18-success)
![Coverage](https://img.shields.io/badge/Coverage-93.53%25-success)
![CLI](https://img.shields.io/badge/CLI_Coverage-100%25-success)

## Project overview

A reproducible inventory management application implementing
RESTful CRUD operations, SQLite persistence, SQLAlchemy ORM,
Jinja2 reporting, automated testing, Gunicorn serving and
hardened Docker deployment.

![Achievements](portfolio/summary/28-project-achievements.png)

## Verified results

| Metric | Result |
|---|---:|
| Main tasks | 8/8 |
| Challenge extensions | 3/3 |
| Automated tests | 18/18 |
| Final test failures | 0 |
| Baseline coverage | 87.12% |
| Final coverage | 93.53% |
| CLI coverage | 100% |
| Troubleshooting drills | 3/3 |
| Persistent inventory records | 6 |
| Total inventory units | 163 |
| Low-stock records | 3 |
| Portfolio graphics | 30 |
| Technical acceptance | PASS |

## System architecture

![Architecture](portfolio/architecture/01-system-architecture.png)

HTTP Client -> Docker -> Gunicorn -> Flask -> SQLAlchemy -> SQLite.

The application uses separate REST and HTML blueprints,
environment-driven configuration and persistent database storage.

## Technology stack

| Component | Version |
|---|---|
| Python | 3.12.3 |
| Flask | 3.0.3 |
| Werkzeug | 3.0.3 |
| Jinja2 | 3.1.4 |
| Flask-SQLAlchemy | 3.1.1 |
| SQLAlchemy | 2.0.31 |
| Gunicorn | 22.0.0 |
| pytest | 8.2.2 |
| pytest-cov | 5.0.0 |
| Docker Engine | 29.9.0 |

## Main lab tasks

| Task | Implementation | Result |
|---|---|---|
| 1 | Application factory and environment | PASS |
| 2 | SQLite, ORM and CLI commands | PASS |
| 3 | REST CRUD and input validation | PASS |
| 4 | Jinja2 stock reporting | PASS |
| 5 | pytest and regression testing | PASS |
| 6 | Gunicorn production configuration | PASS |
| 7 | Docker and persistent volumes | PASS |
| 8 | Troubleshooting and release tagging | PASS |

## Challenge extensions

| Challenge | Implementation | Result |
|---|---|---|
| 1 | REST pagination and validation | PASS |
| 2 | CLI tests and full command coverage | PASS |
| 3 | Multi-stage build and runtime hardening | PASS |

## API endpoints

| Method | Endpoint | Success |
|---|---|---|
| GET | /api/health | 200 |
| GET | /api/items | 200 |
| GET | /api/items/{id} | 200 |
| POST | /api/items | 201 |
| PUT | /api/items/{id} | 200 |
| DELETE | /api/items/{id} | 204 |
| GET | /report | 200 |

Pagination defaults to page 1 and 20 records per page.
The maximum page size is 100.

## Testing and coverage

![Coverage](portfolio/testing/10-overall-coverage.png)

![CLI coverage](portfolio/testing/11-cli-coverage.png)

The final suite contains 18 passing tests.
Statement coverage increased from 87.12% to 93.53%.
CLI coverage increased from 47.37% to 100%.

## Container security

![Security](portfolio/security/23-runtime-hardening.png)

- Dedicated non-root UID 1000.
- Multi-stage Docker build.
- Read-only root filesystem.
- All Linux capabilities dropped.
- No new privileges.
- Restricted 64 MB temporary filesystem.
- Persistent SQLite named volume.
- Loopback-only published port.
- Database connectivity health check.

## Docker image comparison

| Image | Size in bytes |
|---|---:|
| Baseline | 220637244 |
| Hardened | 220637929 |
| Increase | 685 |

The hardened image is approximately 0.00031% larger.
No image-size reduction is claimed.

![Image comparison](portfolio/security/24-image-size-comparison.png)

## Inventory analytics

![Inventory](portfolio/analytics/17-units-by-category.png)

The final persistent inventory contains six records,
163 units, five categories and three low-stock records.

The separate host database contains five records and
157 units. Its original checksum was preserved.

## Operational troubleshooting

![Troubleshooting](portfolio/security/26-troubleshooting-drills.png)

All three controlled failure scenarios were successfully
diagnosed and resolved: port conflict, SQLite permissions
and incorrect health-check endpoint.

## Repository contents

- app/: Flask application source and templates.
- tests/: Automated API and CLI tests.
- evidence/: Actual execution results and validation reports.
- portfolio/: Thirty professional engineering graphics.
- tools/: Reproducible portfolio generator.
- docs/: Technical documentation.
- Dockerfile: Hardened multi-stage image.
- Dockerfile.baseline: Original baseline image.
- requirements files: Pinned project dependencies.

## Technical documentation

- [Architecture](docs/ARCHITECTURE.md)
- [API reference](docs/API.md)
- [Reproduction guide](docs/REPRODUCTION.md)
- [Testing and coverage](docs/TESTING.md)
- [Security assessment](docs/SECURITY.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Execution evidence](docs/EVIDENCE.md)
- [Portfolio gallery](portfolio/README.md)
- [Evidence index](evidence/README.md)

## Final acceptance evidence

[Machine-readable acceptance summary](evidence/final-acceptance-summary.json)

The baseline Git release is preserved as v1.0.0.
All final technical acceptance checks passed.

## Limitations

This is an educational engineering project, not an
internet-ready production service. Authentication,
authorization, TLS and formal vulnerability assessment
are outside the completed scope.

Pinned dependencies should be reviewed before real deployment.
Eleven application statements remain uncovered.

## Author

**Tariq Hussain**

Python, Flask, REST APIs, SQLAlchemy, automated testing,
Docker, application security and operational troubleshooting.

![Completion](portfolio/summary/30-final-completion.png)
