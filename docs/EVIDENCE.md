# Execution Evidence

Author: Tariq Hussain

## Evidence organization

| Prefix | Scope |
|---|---|
| task1- | Environment and application factory |
| task2- | Database and CLI |
| task3- | REST CRUD |
| task4- | Jinja2 reporting |
| task5- | Tests and regression |
| task6- | Gunicorn operations |
| task7- | Docker persistence |
| task8- | Troubleshooting |
| challenge1- | Pagination |
| challenge2- | CLI coverage |
| challenge3- | Hardened deployment |
| final- | Technical acceptance |

## Key results

- [Acceptance summary](../evidence/final-acceptance-summary.json)
- [Coverage](../evidence/final-coverage.json)
- [Tests](../evidence/final-tests.txt)
- [Inventory](../evidence/final-inventory.json)
- [Runtime security](../evidence/challenge3-runtime-security.json)
- [Image sizes](../evidence/challenge3-image-sizes.json)

Intentional failure logs document controlled diagnostic
exercises, not unresolved final defects.

## Integrity verification

After the final integrity manifest is generated:

    sha256sum -c evidence/SHA256SUMS

The historical host database checksum references a local
runtime database intentionally excluded from Git.

Archived measurements describe the original lab execution.
Future executions may have different timestamps, image
sizes and container identifiers.
