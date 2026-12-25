# API Prototyper – Inventory API

This folder contains the OpenAPI 3.0 specification for the Inventory API, generated with AI assistance from the requirements in `api_requirements.md`.

## Files

| File | Description |
|------|-------------|
| `api_requirements.md` | Functional and non-functional requirements (domain, users, core operations, validation rules). |
| `api_specification.yaml` | OpenAPI 3.0.3 specification in YAML. |
| `api_specification.json` | Same specification in JSON. Both files describe the same API. |
| `README.md` | This file. |

## What the specification covers

- **Authentication:** JWT Bearer authentication through `POST /auth/login`. Tokens expire after 3600 seconds.
- **CRUD operations:** Products (`/products`, `/products/{productId}`) and stock movements (`/stock-movements`).
- **Pagination:** `page` and `limit` query parameters (maximum 100 items per page) on all list endpoints. Responses include a `pagination` object.
- **Error handling:** A shared `Error` schema (`code`, `message`, `details`) used by reusable responses: `400`, `401`, `403`, `404`, `409`, and `429`.
- **Reports:** Low-stock products (`/reports/low-stock`).

## Endpoints

| Method | Path | Purpose | Access |
|--------|------|---------|--------|
| POST | `/auth/login` | Obtain a JWT | Public |
| GET | `/products` | List and search products | Authenticated |
| POST | `/products` | Create a product | Administrator |
| GET | `/products/{productId}` | Get a product | Authenticated |
| PUT | `/products/{productId}` | Update a product | Administrator |
| DELETE | `/products/{productId}` | Deactivate a product (soft delete) | Administrator |
| GET | `/stock-movements` | List stock movements | Authenticated |
| POST | `/stock-movements` | Record a stock entry or exit | Authenticated |
| GET | `/reports/low-stock` | List low-stock products | Authenticated |

## How to view the specification

1. Open [Swagger Editor](https://editor.swagger.io).
2. Paste the contents of `api_specification.yaml`, or use **File > Import file** and select `api_specification.json`.
3. Review the endpoints and try the examples.

## Validation rules in the schema

- **Price:** `price` must be greater than 0. It is defined as `minimum: 0.01` (one cent), which is valid in both OpenAPI 3.0.3 and 3.1.
- **Stock:** `stock` and `stockAfter` cannot be negative.
- **SKU:** `sku` must be unique across the catalog (enforced by the implementation, described in the field).
- **Stock movements:** `type` accepts only `in` or `out`, and `quantity` must be at least 1.

## Notes

- Server URLs (`api.inventory.example.com`) are placeholders. Replace them with the real hosts before use.
- The "Execute" button in Swagger Editor fails with "Failed to fetch" while those placeholder URLs are used. This is expected until a running API exists at a real URL.
- The specification was AI-generated and should be checked against the requirements and against the running implementation once it exists.