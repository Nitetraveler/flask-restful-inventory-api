# Testing and Coverage

Author: Tariq Hussain

## Test execution

    source .venv/bin/activate
    pytest -v
    pytest --cov=app --cov-report=term-missing -q

## Measured results

| Metric | Baseline | Final |
|---|---:|---:|
| Tests passed | 11 | 18 |
| Test failures | 0 | 0 |
| Statement coverage | 87.12% | 93.53% |
| CLI coverage | 47.37% | 100% |

## Module coverage

| Module | Statements | Missing | Coverage |
|---|---:|---:|---:|
| __init__.py | 23 | 0 | 100% |
| commands.py | 19 | 0 | 100% |
| extensions.py | 2 | 0 | 100% |
| models.py | 14 | 1 | 92.86% |
| routes.py | 104 | 10 | 90.38% |
| views.py | 8 | 0 | 100% |
| Total | 170 | 11 | 93.53% |

The test suite uses an isolated in-memory SQLite database.
The original host database checksum remained unchanged.

A deliberate DELETE regression was detected and corrected.
Failure and recovery evidence are preserved.

Eleven statements remain uncovered.
No claim of complete statement or branch coverage is made.

![Coverage](../portfolio/testing/12-module-coverage.png)
