# REST API Reference

Author: Tariq Hussain

## Endpoints

| Method | Path | Success |
|---|---|---|
| GET | /api/health | 200 |
| GET | /api/items | 200 |
| GET | /api/items/{id} | 200 |
| POST | /api/items | 201 |
| PUT | /api/items/{id} | 200 |
| DELETE | /api/items/{id} | 204 |
| GET | /report | 200 |

## Example requests

    curl -fsS http://127.0.0.1:8080/api/health | jq

    curl -fsS 'http://127.0.0.1:8080/api/items?page=1&per_page=2' | jq

    curl -fsS 'http://127.0.0.1:8080/api/items?category=network' | jq

## Create an item

    curl -fsS -X POST http://127.0.0.1:8080/api/items -H 'Content-Type: application/json' -d '{"name":"Demo Item","quantity":10}'

Use the returned ID for subsequent GET, PUT and DELETE requests.

## Validation

Name is required and limited to 80 characters.
Quantity must be a non-negative integer, excluding booleans.
Category and location are optional validated strings.
Unknown fields and duplicate names are rejected.

PUT requires name and quantity.
Omitted optional fields retain their existing values.

## Error responses

| Status | Meaning |
|---|---|
| 400 | Invalid JSON or pagination |
| 404 | Missing item or unavailable page |
| 409 | Duplicate item name |
| 422 | Field validation failure |
| 503 | Database connectivity failure |

The 503 branch exists but is not independently covered
by the final automated test suite.

## Pagination

Default page: 1.
Default page size: 20.
Maximum page size: 100.

Response metadata includes count, items, page, per_page,
pages and total.

![Pagination](../portfolio/architecture/05-pagination-workflow.png)
